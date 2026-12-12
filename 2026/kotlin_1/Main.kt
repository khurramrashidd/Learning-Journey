fun main() {
    println("System Initialized.")
    
    val language = "Kotlin"
    val purpose = "High-performance backend & Android development"
    
    println("Language: $language")
    println("Primary Use: $purpose")
    
    // A quick test of Kotlin's string templates and logic
    val numbers = listOf(1, 2, 3, 4, 5)
    val evens = numbers.filter { it % 2 == 0 }
    
    println("Even numbers from our list: $evens")
}