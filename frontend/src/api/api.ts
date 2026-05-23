import axios from "axios";

const API = "http://127.0.0.1:8000/api/todo/";

export const getTodos = () => axios.get(API);
export const addTodo = (data: { title: string }) => axios.post(API, data);
export const deleteTodo = (id: number) => axios.delete(`${API}${id}`);