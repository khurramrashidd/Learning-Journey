package gemini

import (
	"context"
	"errors"
	"fmt"
	"os"

	"github.com/google/generative-ai-go/genai"
	"google.golang.org/api/option"
)

// ExtractText reads text safely from a Gemini response (latest SDK).
func ExtractText(resp *genai.GenerateContentResponse) (string, error) {
	if resp == nil {
		return "", errors.New("nil response")
	}

	if len(resp.Candidates) == 0 {
		return "", errors.New("no candidates returned")
	}

	c := resp.Candidates[0]

	if c.Content == nil || len(c.Content.Parts) == 0 {
		return "", errors.New("no content parts returned")
	}

	part := c.Content.Parts[0]

	// CASE 1: Text response (most common)
	if txt, ok := part.(genai.Text); ok {
		// genai.Text is just a string type → convert directly
		return string(txt), nil
	}

	// CASE 2: Sometimes Gemini sends responses as fmt.Stringer
	if s, ok := part.(fmt.Stringer); ok {
		return s.String(), nil
	}

	// Fallback — Convert to string
	return fmt.Sprint(part), nil
}

func Generate(prompt string) (string, error) {
	apiKey := os.Getenv("GEMINI_API_KEY")
	if apiKey == "" {
		return "", errors.New("GEMINI_API_KEY missing")
	}

	ctx := context.Background()
	client, err := genai.NewClient(ctx, option.WithAPIKey(apiKey))
	if err != nil {
		return "", err
	}

	model := client.GenerativeModel("gemini-2.5-flash")

	resp, err := model.GenerateContent(ctx, genai.Text(prompt))
	if err != nil {
		return "", err
	}

	return ExtractText(resp)
}
