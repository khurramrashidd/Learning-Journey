package todo

import (
	"encoding/json"
	"net/http"
)

type Handler struct {
	service *Service
}

func NewHandler(s *Service) *Handler {
	return &Handler{service: s}
}

func (h *Handler) GetTodos(w http.ResponseWriter, r *http.Request) {
	json.NewEncoder(w).Encode(h.service.GetAll())
}

func (h *Handler) CreateTodo(w http.ResponseWriter, r *http.Request) {
	var input struct {
		Task string `json:"task"`
	}

	if err := json.NewDecoder(r.Body).Decode(&input); err != nil {
		http.Error(w, err.Error(), http.StatusBadRequest)
		return
	}

	todo := h.service.Create(input.Task)
	json.NewEncoder(w).Encode(todo)
}
