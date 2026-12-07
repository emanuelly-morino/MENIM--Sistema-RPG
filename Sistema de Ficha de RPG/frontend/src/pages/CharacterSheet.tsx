import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import { personagemApi } from "../api/personagemApi";
import type { Character } from "../types";

export default function CharacterSheet() {
  const {id}=useParams();
  const [character,setCharacter]=useState<Character>();
  const [tab,setTab]=useState("principal");
  const [error,setError]=useState("");
  useEffect(()=>{if(id) personagemApi.get(Number(id)).then(r=>setCharacter(r.data.data)).catch(e=>setError(String(e)));},[id]);
  if(error)return <div className="page"><div className="alert">{error}</div></div>;
  if(!character)return <div className="page"><div className="empty">Abrindo ficha…</div></div>;
  const mod=(key:string)=>character.modificadores[key]>=0?`+${character.modificadores[key]}`:character.modificadores[key];
  return (
    <section className="sheet-page">
      <div className="sheet-header"><div className="sheet-avatar">{character.nome.charAt(0)}</div><div><p className="eyebrow">Nível {character.nivel} · {character.alinhamento}</p><h1>{character.nome}</h1><p>{character.raca?.nome} · {character.classe?.nome} · {character.antecedente?.nome}</p></div><div className="sheet-actions"><button onClick={()=>window.print()} className="button secondary">Imprimir</button><Link to="/" className="button">Voltar</Link></div></div>
      <nav className="sheet-tabs">{["principal","combate","pericias","magias","equipamentos","historia"].map(tabName=><button key={tabName} className={tab===tabName?"active":""} onClick={()=>setTab(tabName)}>{tabName[0].toUpperCase()+tabName.slice(1)}</button>)}</nav>
      {tab==="principal"&&<div className="sheet-grid">
        <div className="attribute-panel">{[["forca","FOR"],["destreza","DES"],["constituicao","CON"],["inteligencia","INT"],["sabedoria","SAB"],["carisma","CAR"]].map(([key,label])=><div className="attribute-card" key={key}><span>{label}</span><strong>{character.atributos[key]}</strong><b>{mod(key)}</b></div>)}</div>
        <div className="content-card"><h2>Combate rápido</h2><div className="combat-grid"><Stat label="Classe de Armadura" value={character.derivados.classe_armadura}/><Stat label="Iniciativa" value={mod("destreza")}/><Stat label="Deslocamento" value={`${character.derivados.deslocamento} pés`}/><Stat label="Pontos de Vida" value={`${character.pv_atuais}/${character.derivados.pv_maximos}`}/><Stat label="Proficiência" value={`+${character.derivados.bonus_proficiencia}`}/><Stat label="Percepção passiva" value={character.derivados.percepcao_passiva}/></div></div>
      </div>}
      {tab==="combate"&&<div className="content-card"><h2>Combate</h2><div className="combat-grid"><Stat label="Classe de Armadura" value={character.derivados.classe_armadura}/><Stat label="Iniciativa" value={mod("destreza")}/><Stat label="PV atuais" value={character.pv_atuais}/><Stat label="PV temporários" value={character.pv_temporarios}/></div></div>}
      {tab==="pericias"&&<div className="content-card"><h2>Perícias</h2><div className="skills-grid">{Object.entries(character.pericias||{}).map(([name,value])=><div key={name}><span>{name}</span><strong>{value>=0?`+${value}`:value}</strong></div>)}</div></div>}
      {tab==="magias"&&<div className="content-card"><h2>Magias</h2>{character.magias_selecionadas.length?<div className="choice-list">{character.magias_selecionadas.map(name=><div className="choice" key={name}><div><h3>{name}</h3></div></div>)}</div>:<p className="muted">Nenhuma magia selecionada.</p>}</div>}
      {tab==="equipamentos"&&<div className="content-card"><h2>Inventário</h2>{character.inventario.length?<table><thead><tr><th>Item</th><th>Quantidade</th><th>Estado</th></tr></thead><tbody>{character.inventario.map((item:any,index:number)=><tr key={index}><td>{item.nome}</td><td>{item.quantidade||1}</td><td>{item.equipado?"Equipado":"Na mochila"}</td></tr>)}</tbody></table>:<p className="muted">O inventário está vazio.</p>}</div>}
      {tab==="historia"&&<div className="content-card"><h2>História e personalidade</h2><p><b>Personalidade:</b> {character.personalidade||"Não definida"}</p><p><b>História:</b> {character.historia||"Não definida"}</p><p><b>Aparência:</b> {character.aparencia||"Não definida"}</p></div>}
    </section>
  );
}
function Stat({label,value}:{label:string;value:any}){return <div><span>{label}</span><strong>{value}</strong></div>}
