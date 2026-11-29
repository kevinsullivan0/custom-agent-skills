package main

import (
	"bytes"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"regexp"
	"sort"
	"strings"
	"unicode/utf8"
)

const defaultSnippetRunes = 160

type stringList []string

func (s *stringList) UnmarshalJSON(data []byte) error {
	if bytes.Equal(data, []byte("null")) {
		*s = nil
		return nil
	}
	var arr []string
	if err := json.Unmarshal(data, &arr); err == nil {
		*s = arr
		return nil
	}
	var single string
	if err := json.Unmarshal(data, &single); err == nil {
		*s = []string{single}
		return nil
	}
	return errors.New("source/text must be a string or string array")
}

func (s stringList) String() string {
	return strings.Join([]string(s), "")
}

type notebook struct {
	NBFormat      int             `json:"nbformat"`
	NBFormatMinor int             `json:"nbformat_minor"`
	Metadata      json.RawMessage `json:"metadata"`
	Cells         []cell          `json:"cells"`
}

type cell struct {
	CellType       string           `json:"cell_type"`
	Source         stringList       `json:"source"`
	ExecutionCount *int             `json:"execution_count"`
	Outputs        []notebookOutput `json:"outputs"`
}

type notebookOutput struct {
	OutputType string                     `json:"output_type"`
	Name       string                     `json:"name"`
	Text       stringList                 `json:"text"`
	EName      string                     `json:"ename"`
	EValue     string                     `json:"evalue"`
	Traceback  stringList                 `json:"traceback"`
	Data       map[string]json.RawMessage `json:"data"`
}

type options struct {
	force      bool
	maxCells   int
	maxSnippet int
	ignoreCase bool
}

func main() {
	if err := run(os.Args[1:], os.Stdout, os.Stderr); err != nil {
		fmt.Fprintln(os.Stderr, "error:", err)
		os.Exit(1)
	}
}

func run(args []string, stdout, stderr io.Writer) error {
	opts, rest, err := parseArgs(args)
	if err != nil {
		return err
	}
	if len(rest) == 0 {
		usage(stdout)
		return nil
	}

	switch rest[0] {
	case "summary":
		if len(rest) != 2 {
			return fmt.Errorf("usage: nbinspect summary <path.ipynb>")
		}
		nb, path, err := loadNotebook(rest[1], opts.force)
		if err != nil {
			return err
		}
		return printSummary(stdout, path, nb, opts)
	case "cell":
		if len(rest) != 3 {
			return fmt.Errorf("usage: nbinspect cell <path.ipynb> <index>")
		}
		nb, _, err := loadNotebook(rest[1], opts.force)
		if err != nil {
			return err
		}
		idx, err := parseIndex(rest[2], len(nb.Cells))
		if err != nil {
			return err
		}
		return printCell(stdout, nb, idx)
	case "imports":
		if len(rest) != 2 {
			return fmt.Errorf("usage: nbinspect imports <path.ipynb>")
		}
		nb, path, err := loadNotebook(rest[1], opts.force)
		if err != nil {
			return err
		}
		return printImports(stdout, path, nb)
	case "find":
		if len(rest) != 3 {
			return fmt.Errorf("usage: nbinspect find <path.ipynb> <pattern>")
		}
		nb, path, err := loadNotebook(rest[1], opts.force)
		if err != nil {
			return err
		}
		return printFind(stdout, path, nb, rest[2], opts)
	case "outputs":
		if len(rest) != 2 {
			return fmt.Errorf("usage: nbinspect outputs <path.ipynb>")
		}
		nb, path, err := loadNotebook(rest[1], opts.force)
		if err != nil {
			return err
		}
		return printOutputs(stdout, path, nb, opts)
	case "help", "-h", "--help":
		usage(stdout)
		return nil
	default:
		return fmt.Errorf("unknown command %q", rest[0])
	}
}

func parseArgs(args []string) (options, []string, error) {
	opts := options{maxCells: 120, maxSnippet: defaultSnippetRunes, ignoreCase: true}
	rest := make([]string, 0, len(args))
	for i := 0; i < len(args); i++ {
		a := args[i]
		switch {
		case a == "--force":
			opts.force = true
		case a == "-i":
			opts.ignoreCase = true
		case a == "--case-sensitive":
			opts.ignoreCase = false
		case a == "--max-cells" || a == "--snippet":
			if i+1 >= len(args) {
				return opts, nil, fmt.Errorf("%s requires a value", a)
			}
			var n int
			if _, err := fmt.Sscanf(args[i+1], "%d", &n); err != nil {
				return opts, nil, fmt.Errorf("invalid %s value %q", a, args[i+1])
			}
			if a == "--max-cells" {
				opts.maxCells = n
			} else {
				opts.maxSnippet = n
			}
			i++
		case strings.HasPrefix(a, "--max-cells="):
			if _, err := fmt.Sscanf(strings.TrimPrefix(a, "--max-cells="), "%d", &opts.maxCells); err != nil {
				return opts, nil, fmt.Errorf("invalid --max-cells value %q", a)
			}
		case strings.HasPrefix(a, "--snippet="):
			if _, err := fmt.Sscanf(strings.TrimPrefix(a, "--snippet="), "%d", &opts.maxSnippet); err != nil {
				return opts, nil, fmt.Errorf("invalid --snippet value %q", a)
			}
		default:
			rest = append(rest, a)
		}
	}
	return opts, rest, nil
}

func usage(w io.Writer) {
	fmt.Fprintln(w, `nbinspect is a read-only Jupyter notebook inspector.

Usage:
  nbinspect [flags] summary <path.ipynb>
  nbinspect [flags] cell <path.ipynb> <index>
  nbinspect [flags] imports <path.ipynb>
  nbinspect [flags] find <path.ipynb> <pattern>
  nbinspect [flags] outputs <path.ipynb>

Flags:
  --force          allow non-.ipynb file paths
  --max-cells N   cap listed cells/output rows; 0 means no limit (default 120)
  --snippet N     cap snippet length in runes (default 160)
  -i              case-insensitive find (default true)

This tool never writes notebooks.`)
}

func loadNotebook(path string, force bool) (*notebook, string, error) {
	cleaned := filepath.Clean(path)
	if !force && strings.ToLower(filepath.Ext(cleaned)) != ".ipynb" {
		return nil, cleaned, fmt.Errorf("refusing non-.ipynb file %q; pass --force to inspect anyway", path)
	}
	data, err := os.ReadFile(cleaned)
	if err != nil {
		return nil, cleaned, err
	}
	var nb notebook
	dec := json.NewDecoder(bytes.NewReader(data))
	if err := dec.Decode(&nb); err != nil {
		return nil, cleaned, fmt.Errorf("invalid notebook JSON: %w", err)
	}
	if len(nb.Cells) == 0 && nb.NBFormat == 0 {
		return nil, cleaned, errors.New("file does not look like a Jupyter notebook")
	}
	return &nb, cleaned, nil
}

func parseIndex(raw string, count int) (int, error) {
	var idx int
	if _, err := fmt.Sscanf(raw, "%d", &idx); err != nil {
		return 0, fmt.Errorf("invalid cell index %q", raw)
	}
	if idx < 0 || idx >= count {
		return 0, fmt.Errorf("cell index %d out of range 0..%d", idx, count-1)
	}
	return idx, nil
}

func printSummary(w io.Writer, path string, nb *notebook, opts options) error {
	counts := map[string]int{}
	totalOutputs := 0
	for _, c := range nb.Cells {
		counts[c.CellType]++
		totalOutputs += len(c.Outputs)
	}
	fmt.Fprintf(w, "Notebook: %s\n", path)
	fmt.Fprintf(w, "Format: %d.%d\n", nb.NBFormat, nb.NBFormatMinor)
	fmt.Fprintf(w, "Cells: %d (%s)\n", len(nb.Cells), formatCounts(counts))
	fmt.Fprintf(w, "Outputs: %d\n\n", totalOutputs)
	fmt.Fprintln(w, "Cells:")
	limit := applyLimit(len(nb.Cells), opts.maxCells)
	for i := 0; i < limit; i++ {
		c := nb.Cells[i]
		src := c.Source.String()
		fmt.Fprintf(w, "%03d %-8s lines=%-3d outputs=%-2d exec=%s first=%q\n", i, c.CellType, lineCount(src), len(c.Outputs), execCount(c.ExecutionCount), snippet(firstNonEmptyLine(src), opts.maxSnippet))
	}
	printTruncated(w, len(nb.Cells), limit, "cells")
	return nil
}

func printCell(w io.Writer, nb *notebook, idx int) error {
	c := nb.Cells[idx]
	fmt.Fprintf(w, "Cell: %d\nType: %s\nExecutionCount: %s\nOutputs: %d (omitted)\n--- source ---\n", idx, c.CellType, execCount(c.ExecutionCount), len(c.Outputs))
	fmt.Fprint(w, c.Source.String())
	if !strings.HasSuffix(c.Source.String(), "\n") {
		fmt.Fprintln(w)
	}
	return nil
}

var importPattern = regexp.MustCompile(`^\s*(using\s+|import\s+|include\s*\(|#?\s*using\s+Revise|Pkg\.|push!\s*\(\s*LOAD_PATH|cd\s*\(|run\s*\(|;|\!)`)

func printImports(w io.Writer, path string, nb *notebook) error {
	fmt.Fprintf(w, "Notebook: %s\n", path)
	found := 0
	for i, c := range nb.Cells {
		if c.CellType != "code" {
			continue
		}
		for _, line := range strings.Split(c.Source.String(), "\n") {
			trimmed := strings.TrimSpace(line)
			if trimmed == "" {
				continue
			}
			if importPattern.MatchString(line) {
				fmt.Fprintf(w, "%03d: %s\n", i, snippet(trimmed, 240))
				found++
			}
		}
	}
	if found == 0 {
		fmt.Fprintln(w, "No import/include/path-loading lines found.")
	}
	return nil
}

func printFind(w io.Writer, path string, nb *notebook, pattern string, opts options) error {
	needle := pattern
	if opts.ignoreCase {
		needle = strings.ToLower(needle)
	}
	fmt.Fprintf(w, "Notebook: %s\nPattern: %q\n", path, pattern)
	matches := 0
	for i, c := range nb.Cells {
		if opts.maxCells > 0 && matches >= opts.maxCells {
			break
		}
		lines := strings.Split(c.Source.String(), "\n")
		for lineNo, line := range lines {
			hay := line
			if opts.ignoreCase {
				hay = strings.ToLower(hay)
			}
			if strings.Contains(hay, needle) {
				fmt.Fprintf(w, "%03d:%d %-8s %s\n", i, lineNo+1, c.CellType, snippet(strings.TrimSpace(line), opts.maxSnippet))
				matches++
				break
			}
		}
	}
	if matches == 0 {
		fmt.Fprintln(w, "No matches.")
	}
	return nil
}

func printOutputs(w io.Writer, path string, nb *notebook, opts options) error {
	fmt.Fprintf(w, "Notebook: %s\n", path)
	rows := 0
	for i, c := range nb.Cells {
		if len(c.Outputs) == 0 {
			continue
		}
		if opts.maxCells > 0 && rows >= opts.maxCells {
			break
		}
		fmt.Fprintf(w, "%03d %-8s outputs=%d\n", i, c.CellType, len(c.Outputs))
		for j, out := range c.Outputs {
			fmt.Fprintf(w, "    [%d] %s", j, out.OutputType)
			details := outputDetails(out, opts.maxSnippet)
			if details != "" {
				fmt.Fprintf(w, " %s", details)
			}
			fmt.Fprintln(w)
		}
		rows++
	}
	if rows == 0 {
		fmt.Fprintln(w, "No outputs.")
	}
	return nil
}

func outputDetails(out notebookOutput, maxSnippet int) string {
	switch out.OutputType {
	case "stream":
		text := normalizeSpace(out.Text.String())
		return fmt.Sprintf("name=%s text=%q bytes=%d", emptyDash(out.Name), snippet(text, maxSnippet), len(out.Text.String()))
	case "error":
		return fmt.Sprintf("ename=%s evalue=%q traceback_lines=%d", emptyDash(out.EName), snippet(out.EValue, maxSnippet), len(out.Traceback))
	case "display_data", "execute_result":
		keys := make([]string, 0, len(out.Data))
		total := 0
		for k, v := range out.Data {
			keys = append(keys, k)
			total += len(v)
		}
		sort.Strings(keys)
		detail := fmt.Sprintf("mime=%s bytes=%d", strings.Join(keys, ","), total)
		if raw, ok := out.Data["text/plain"]; ok {
			var sl stringList
			var s string
			if json.Unmarshal(raw, &sl) == nil {
				s = sl.String()
			} else if json.Unmarshal(raw, &s) == nil {
				// already set
			}
			if s != "" {
				detail += fmt.Sprintf(" text=%q", snippet(normalizeSpace(s), maxSnippet))
			}
		}
		return detail
	default:
		return ""
	}
}

func formatCounts(counts map[string]int) string {
	keys := make([]string, 0, len(counts))
	for k := range counts {
		keys = append(keys, k)
	}
	sort.Strings(keys)
	parts := make([]string, 0, len(keys))
	for _, k := range keys {
		parts = append(parts, fmt.Sprintf("%s=%d", k, counts[k]))
	}
	return strings.Join(parts, ", ")
}

func applyLimit(total, max int) int {
	if max <= 0 || max > total {
		return total
	}
	return max
}

func printTruncated(w io.Writer, total, shown int, label string) {
	if shown < total {
		fmt.Fprintf(w, "... truncated %d additional %s; rerun with --max-cells 0 to show all.\n", total-shown, label)
	}
}

func execCount(v *int) string {
	if v == nil {
		return "-"
	}
	return fmt.Sprintf("%d", *v)
}

func lineCount(s string) int {
	if s == "" {
		return 0
	}
	return len(strings.Split(strings.TrimRight(s, "\n"), "\n"))
}

func firstNonEmptyLine(s string) string {
	for _, line := range strings.Split(s, "\n") {
		if strings.TrimSpace(line) != "" {
			return strings.TrimSpace(line)
		}
	}
	return ""
}

func snippet(s string, maxRunes int) string {
	if maxRunes <= 0 {
		return ""
	}
	s = strings.TrimSpace(s)
	if utf8.RuneCountInString(s) <= maxRunes {
		return s
	}
	r := []rune(s)
	if maxRunes <= 1 {
		return string(r[:maxRunes])
	}
	return string(r[:maxRunes-1]) + "…"
}

func normalizeSpace(s string) string {
	return strings.Join(strings.Fields(s), " ")
}

func emptyDash(s string) string {
	if s == "" {
		return "-"
	}
	return s
}
