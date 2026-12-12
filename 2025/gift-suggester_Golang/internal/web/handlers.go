package web

import (
	"net/http"
	"strings"

	"gift-suggester/internal/gemini"
	"gift-suggester/internal/gift"
)

func HandleIndex(w http.ResponseWriter, r *http.Request) {
	templates.ExecuteTemplate(w, "index.html", nil)
}

func HandleSuggest(w http.ResponseWriter, r *http.Request) {
	r.ParseForm()

	person := strings.TrimSpace(r.FormValue("person"))
	context := strings.TrimSpace(r.FormValue("context"))

	if person == "" {
		http.Error(w, "Recipient required", 400)
		return
	}

	prompt := gift.BuildPrompt(person, context)

	resp, err := gemini.Generate(prompt)

	suggestions := gift.ParseSuggestions(resp)

	data := map[string]any{
		"Result": suggestions,
		"Raw":    resp,
		"Error":  err,
	}

	templates.ExecuteTemplate(w, "index.html", data)
}
