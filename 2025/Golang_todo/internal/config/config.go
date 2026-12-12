package config

import (
	"log"
	"os"
)

type Config struct {
	ServerPort string
}

func Load() *Config {
	cfg := &Config{
		ServerPort: getEnv("SERVER_PORT", "8080"),
	}

	log.Printf("Config loaded: %+v\n", cfg)
	return cfg
}

func getEnv(key, fallback string) string {
	value := os.Getenv(key)
	if value == "" {
		return fallback
	}
	return value
}
