import axios from "axios";

export const api = axios.create({ baseURL: "/api/v1", timeout: 10000 });
api.interceptors.response.use(
  response => response,
  error => Promise.reject(error.response?.data?.error?.message || "Não foi possível conectar ao servidor")
);
