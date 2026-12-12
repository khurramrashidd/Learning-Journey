use rand::Rng;
use std::io;

fn main() {

    let charset = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*";

    println!("Enter password length:");

    let mut length = String::new();
    io::stdin()
        .read_line(&mut length)
        .expect("Failed to read input");

    let length: usize = length.trim().parse().expect("Enter a number");

    let mut rng = rand::thread_rng();

    let password: String = (0..length)
        .map(|_| {
            let index = rng.gen_range(0..charset.len());
            charset.chars().nth(index).unwrap()
        })
        .collect();

    println!("\nGenerated Password: {}", password);
}