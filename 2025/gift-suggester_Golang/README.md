🎁 Gift Suggester (Go + Gemini)

A simple Go web application that uses Google Gemini 2.5 Flash to suggest personalized gift ideas. 

🚀 Features

Ask who the gift is for

AI generates 3 gift suggestions

Amazon link for each suggestion

Simple HTML UI

Uses official Google Gemini Go SDK

📦 Requirements

Go 1.21 or higher

Google Gemini API Key

🔧 Setup
1. Clone the project
git clone https://github.com/yourname/gift-suggester.git
cd gift-suggester

2. Create a .env file in the project folder
GEMINI_API_KEY=YOUR_API_KEY_HERE

3. Install dependencies
go mod tidy


If needed:

go get github.com/google/generative-ai-go/genai
go get google.golang.org/api/option
go mod tidy

▶️ Run the app
go run ./cmd/server


Open your browser:

http://localhost:8080

📘 How to Use

Enter who the gift is for

(Optional) Add context

Click Suggest Gifts

AI-generated gifts + Amazon links will appear

📁 Project Structure
cmd/server/main.go      → app entry
internal/gemini         → Gemini SDK wrapper
internal/gift           → prompt + parsing
internal/web            → handlers + templates
web/templates/index.html → UI
