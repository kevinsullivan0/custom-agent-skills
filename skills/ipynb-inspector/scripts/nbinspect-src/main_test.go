package main

import (
	"bytes"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const sampleNotebook = `{
  "nbformat": 4,
  "nbformat_minor": 5,
  "metadata": {},
  "cells": [
    {"cell_type": "markdown", "metadata": {}, "source": ["# Title\n", "Some text"]},
    {"cell_type": "code", "metadata": {}, "execution_count": 3, "source": ["using LinearAlgebra\n", "include(\"two_site.jl\")\n", "x = 1"], "outputs": [
      {"output_type": "stream", "name": "stdout", "text": ["hello\n"]},
      {"output_type": "execute_result", "data": {"text/plain": ["1"], "image/png": "abc"}, "metadata": {}, "execution_count": 3}
    ]},
    {"cell_type": "code", "metadata": {}, "execution_count": null, "source": "error(\"boom\")", "outputs": [
      {"output_type": "error", "ename": "ErrorException", "evalue": "boom", "traceback": ["line1", "line2"]}
    ]}
  ]
}`

func writeSample(t *testing.T) string {
	t.Helper()
	dir := t.TempDir()
	path := filepath.Join(dir, "sample.ipynb")
	if err := os.WriteFile(path, []byte(sampleNotebook), 0o600); err != nil {
		t.Fatal(err)
	}
	return path
}

func runCapture(t *testing.T, args ...string) (string, string) {
	t.Helper()
	var out, errOut bytes.Buffer
	if err := run(args, &out, &errOut); err != nil {
		t.Fatalf("run(%v) error: %v stderr=%s", args, err, errOut.String())
	}
	return out.String(), errOut.String()
}

func TestSummary(t *testing.T) {
	path := writeSample(t)
	out, _ := runCapture(t, "summary", path)
	for _, want := range []string{"Cells: 3", "code=2", "markdown=1", "001 code", "outputs=2"} {
		if !strings.Contains(out, want) {
			t.Fatalf("summary missing %q\n%s", want, out)
		}
	}
}

func TestCellOmitsOutputs(t *testing.T) {
	path := writeSample(t)
	out, _ := runCapture(t, "cell", path, "1")
	if !strings.Contains(out, "include(\"two_site.jl\")") {
		t.Fatalf("cell source missing include line\n%s", out)
	}
	if strings.Contains(out, "hello") {
		t.Fatalf("cell output leaked into source output\n%s", out)
	}
}

func TestImports(t *testing.T) {
	path := writeSample(t)
	out, _ := runCapture(t, "imports", path)
	if !strings.Contains(out, "using LinearAlgebra") || !strings.Contains(out, "include(\"two_site.jl\")") {
		t.Fatalf("imports missing expected lines\n%s", out)
	}
}

func TestFind(t *testing.T) {
	path := writeSample(t)
	out, _ := runCapture(t, "find", path, "linearalgebra")
	if !strings.Contains(out, "001:1 code") {
		t.Fatalf("find missing case-insensitive match\n%s", out)
	}
}

func TestOutputs(t *testing.T) {
	path := writeSample(t)
	out, _ := runCapture(t, "outputs", path)
	for _, want := range []string{"stream name=stdout", "mime=image/png,text/plain", "ErrorException"} {
		if !strings.Contains(out, want) {
			t.Fatalf("outputs missing %q\n%s", want, out)
		}
	}
}

func TestRejectsNonNotebook(t *testing.T) {
	dir := t.TempDir()
	path := filepath.Join(dir, "sample.json")
	if err := os.WriteFile(path, []byte(sampleNotebook), 0o600); err != nil {
		t.Fatal(err)
	}
	var out, errOut bytes.Buffer
	err := run([]string{"summary", path}, &out, &errOut)
	if err == nil || !strings.Contains(err.Error(), "refusing non-.ipynb") {
		t.Fatalf("expected non-.ipynb rejection, got err=%v out=%s", err, out.String())
	}
}
