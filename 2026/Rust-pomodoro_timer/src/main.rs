use std::{thread, time::Duration, io};

fn countdown(minutes: u64, label: &str) {
    let total_seconds = minutes * 60;

    println!("\n{} started for {} minutes ⏳", label, minutes);

    for i in (1..=total_seconds).rev() {
        let mins = i / 60;
        let secs = i % 60;

        print!("\rTime Left: {:02}:{:02}", mins, secs);
        std::io::Write::flush(&mut std::io::stdout()).unwrap();

        thread::sleep(Duration::from_secs(1));
    }

    println!("\n✅ {} completed!", label);
}

fn main() {
    println!("🍅 Rust CLI Pomodoro Timer");

    println!("Press ENTER to start...");
    let mut input = String::new();
    io::stdin().read_line(&mut input).unwrap();

    countdown(25, "Work Session");
    countdown(5, "Break Time");

    println!("\n🎉 Pomodoro cycle complete!");
}