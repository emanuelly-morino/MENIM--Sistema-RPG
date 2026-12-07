import { api } from "./api";

export const catalogoApi = {
  racas: () => api.get("/racas"),
  classes: () => api.get("/classes"),
  antecedentes: () => api.get("/antecedentes"),
  equipamentos: () => api.get("/equipamentos"),
  pericias: () => api.get("/pericias"),
  magias: (params?: any) => api.get("/magias", { params }),
  talentos: () => api.get("/talentos"),
};
