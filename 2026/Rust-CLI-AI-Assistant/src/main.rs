use reqwest::blocking::Client;
use serde_json::json;
use std::error::Error;
use std::io;
use std::env;
use dotenv::dotenv;

fn main() -> Result<(), Box<dyn Error>> {
    dotenv().ok();

    println!("🤖 Rust AI CLI (Gemini 3 Flash)");

    let api_key = env::var("GEMINI_API_KEY")
        .expect("API key not found in .env");

    println!("Enter your prompt:");
    let mut prompt = String::new();
    io::stdin().read_line(&mut prompt)?;

    let client = Client::new();

    // ✅ Updated model endpoint
    let url = format!(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent?key={}",
        api_key
    );

    let body = json!({
        "contents": [{
            "parts": [{
                "text": prompt.trim()
            }]
        }]
    });

    let response = client
        .post(&url)
        .json(&body)
        .send()?
        .json::<serde_json::Value>()?;

    // ✅ safer extraction
    let reply = response["candidates"][0]["content"]["parts"][0]["text"]
        .as_str()
        .unwrap_or("No response from AI");

    println!("\n🧠 AI Response:\n{}", reply);

    Ok(())
}