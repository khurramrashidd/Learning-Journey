package web

import (
	"html/template"
	"path/filepath"
)

var templates = template.Must(
	template.New("index.html").
		Funcs(template.FuncMap{
			"add": func(a, b int) int { return a + b },
		}).
		ParseFiles(filepath.Join("web", "templates", "index.html")),
)
