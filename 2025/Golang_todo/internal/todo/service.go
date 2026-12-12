package todo

type Service struct {
	data []Todo
}

func NewService() *Service {
	return &Service{
		data: []Todo{},
	}
}

func (s *Service) GetAll() []Todo {
	return s.data
}

func (s *Service) Create(task string) Todo {
	newTodo := Todo{
		ID:   len(s.data) + 1,
		Task: task,
		Done: false,
	}

	s.data = append(s.data, newTodo)
	return newTodo
}
