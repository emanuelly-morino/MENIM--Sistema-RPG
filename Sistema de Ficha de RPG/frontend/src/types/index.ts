export type CatalogItem = { id: number; nome: string; [key: string]: any };
export type Character = {
  id: number; nome: string; nivel: number; raca?: CatalogItem; classe?: CatalogItem;
  antecedente?: CatalogItem; atributos: Record<string, number>; modificadores: Record<string, number>;
  derivados: Record<string, number>; pericias: Record<string, number>;
  pericias_selecionadas: string[]; inventario: any[]; magias_selecionadas: string[];
  talentos_selecionados: string[]; [key: string]: any;
};
