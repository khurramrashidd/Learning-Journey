package gift

import (
	"fmt"
	"net/url"
	"strings"
)

type Suggestion struct {
	Item    string
	Reason  string
	BuyLink string
}

func BuildPrompt(person, context string) string {
	return fmt.Sprintf(`
Suggest exactly 3 gift ideas.

Recipient: %s
Context: %s

Format:
1. Gift – reason
2. Gift – reason
3. Gift – reason
`, person, context)
}

func ParseSuggestions(text string) []Suggestion {
	lines := strings.Split(text, "\n")
	var out []Suggestion

	for _, line := range lines {
		line = strings.TrimSpace(line)

		if strings.HasPrefix(line, "1.") ||
			strings.HasPrefix(line, "2.") ||
			strings.HasPrefix(line, "3.") {

			parts := strings.SplitN(line, ".", 2)
			content := strings.TrimSpace(parts[1])

			split := strings.SplitN(content, "–", 2)

			item := strings.TrimSpace(split[0])
			reason := ""
			if len(split) > 1 {
				reason = strings.TrimSpace(split[1])
			}

			out = append(out, Suggestion{
				Item:    item,
				Reason:  reason,
				BuyLink: "https://www.amazon.in/s?k=" + url.QueryEscape(item),
			})
		}
	}

	return out
}
