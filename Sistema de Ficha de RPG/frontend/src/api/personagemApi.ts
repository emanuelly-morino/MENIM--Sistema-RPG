import { api } from "./api";
import type { Character } from "../types";

export const personagemApi = {
  list: () => api.get("/personagens"),
  get: (id: number) => api.get<{data: Character}>(`/personagens/${id}`),
  create: (data: any) => api.post<{data: Character}>("/personagens", data),
  update: (id: number, data: any) => api.put<{data: Character}>(`/personagens/${id}`, data),
  remove: (id: number) => api.delete(`/personagens/${id}`),
  duplicate: (id: number) => api.post<{data: Character}>(`/personagens/${id}/duplicar`),
};
