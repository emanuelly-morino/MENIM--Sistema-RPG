import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { personagemApi } from "../api/personagemApi";
import type { Character } from "../types";

export default function CharacterList() {
  const [characters, setCharacters] = useState<Character[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const load = async () => {
    setLoading(true);
    try { setCharacters((await personagemApi.list()).data.data); }
    catch (e) { setError(String(e)); }
    finally { setLoading(false); }
  };
  useEffect(() => { void load(); }, []);

  const remove = async (item: Character) => {
    if (!confirm(`Excluir ${item.nome}?`)) return;
    await personagemApi.remove(item.id); await load();
  };
  const duplicate = async (item: Character) => {
    await personagemApi.duplicate(item.id); await load();
  };

  return (
    <section className="page">
      <div className="page-heading">
        <div><p className="eyebrow">Biblioteca</p><h1>Meus personagens</h1></div>
        <Link className="button" to="/criar">+ Novo personagem</Link>
      </div>
      {loading && <div className="empty">Consultando o grimório…</div>}
      {error && <div className="alert">{error}</div>}
      {!loading && !characters.length && <div className="empty"><strong>Nenhum personagem encontrado</strong><p>Comece criando sua primeira ficha.</p><Link className="button" to="/criar">Criar personagem</Link></div>}
      <div className="character-grid">
        {characters.map(item => (
          <article className="character-card" key={item.id}>
            <div className="portrait">{item.nome.charAt(0).toUpperCase()}</div>
            <div className="card-body">
              <p className="eyebrow">Nível {item.nivel}</p>
              <h2><Link to={`/personagem/${item.id}`}>{item.nome}</Link></h2>
              <p>{item.raca?.nome} · {item.classe?.nome}</p>
              <div className="mini-stats">
                <span><b>{item.derivados?.pv_atuais}</b> PV</span>
                <span><b>{item.derivados?.classe_armadura}</b> CA</span>
                <span><b>{item.derivados?.bonus_proficiencia >= 0 ? `+${item.derivados.bonus_proficiencia}` : item.derivados.bonus_proficiencia}</b> Prof.</span>
              </div>
              <div className="card-actions"><button onClick={() => duplicate(item)}>Duplicar</button><button className="danger" onClick={() => remove(item)}>Excluir</button></div>
            </div>
          </article>
        ))}
      </div>
    </section>
  );
}
