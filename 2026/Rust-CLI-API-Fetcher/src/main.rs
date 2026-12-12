use reqwest;
use serde::Deserialize;
use std::error::Error;

#[derive(Debug, Deserialize)]
struct ApiResponse {
    results: Vec<User>,
}

#[derive(Debug, Deserialize)]
struct User {
    name: Name,
    email: String,
    location: Location,
}

#[derive(Debug, Deserialize)]
struct Name {
    first: String,
    last: String,
}

#[derive(Debug, Deserialize)]
struct Location {
    country: String,
}

fn main() -> Result<(), Box<dyn Error>> {
    println!("🌐 Rust CLI API Fetcher");

    let url = "https://randomuser.me/api/";

    let response = reqwest::blocking::get(url)?;
    let data: ApiResponse = response.json()?;

    for user in data.results {
        println!("\n👤 Name: {} {}", user.name.first, user.name.last);
        println!("📧 Email: {}", user.email);
        println!("🌍 Country: {}", user.location.country);
    }

    Ok(())
}