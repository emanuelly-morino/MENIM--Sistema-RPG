import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { catalogoApi } from "../api/catalogoApi";
import { personagemApi } from "../api/personagemApi";
import type { CatalogItem } from "../types";

const steps = ["Identidade","Raça","Classe","Antecedente","Atributos","Perícias","Equipamentos","Magias","Talentos","Revisão","Finalização"];
const attributeKeys = [
  ["forca","Força"],["destreza","Destreza"],["constituicao","Constituição"],
  ["inteligencia","Inteligência"],["sabedoria","Sabedoria"],["carisma","Carisma"]
] as const;
type AttributeKey = typeof attributeKeys[number][0];
type InventoryItem = { nome: string; quantidade: number; equipado: boolean };
type CharacterDraft = {
  nome: string;
  nome_jogador: string;
  alinhamento: string;
  aparencia: string;
  personalidade: string;
  historia: string;
  raca_id: string;
  classe_id: string;
  antecedente_id: string;
  forca: number;
  destreza: number;
  constituicao: number;
  inteligencia: number;
  sabedoria: number;
  carisma: number;
  pericias_selecionadas: string[];
  inventario: InventoryItem[];
  magias_selecionadas: string[];
  talentos_selecionados: string[];
};

const initial = {
  nome:"", nome_jogador:"", alinhamento:"Neutro e Bom", aparencia:"", personalidade:"",
  historia:"", raca_id:"", classe_id:"", antecedente_id:"",
  forca:10,destreza:10,constituicao:10,inteligencia:10,sabedoria:10,carisma:10,
  pericias_selecionadas:[] as string[], inventario:[] as any[],
  magias_selecionadas:[] as string[], talentos_selecionados:[] as string[]
};

export default function CharacterCreator() {
  const navigate = useNavigate();
  const [step,setStep] = useState(0);
  const [data,setData] = useState<CharacterDraft>(() => {
    const saved = localStorage.getItem("character-draft");
    return saved ? {...initial,...JSON.parse(saved)} : initial;
  });
  const [catalog,setCatalog] = useState<Record<string,CatalogItem[]>>({});
  const [error,setError] = useState("");
  const [saving,setSaving] = useState(false);

  useEffect(() => {
    Promise.all([
      catalogoApi.racas(),catalogoApi.classes(),catalogoApi.antecedentes(),
      catalogoApi.equipamentos(),catalogoApi.pericias(),catalogoApi.magias(),
      catalogoApi.talentos()
    ]).then(([r,c,a,e,p,m,t]) => setCatalog({
      racas:r.data.data,classes:c.data.data,antecedentes:a.data.data,equipamentos:e.data.data,
      pericias:p.data.data,magias:m.data.data,talentos:t.data.data
    })).catch(e => setError(String(e)));
  }, []);
  useEffect(() => { localStorage.setItem("character-draft",JSON.stringify(data)); },[data]);

  const set = <K extends keyof CharacterDraft>(key:K,value:CharacterDraft[K]) =>
    setData(prev => ({...prev,[key]:value}));
  const toggle = (key:"pericias_selecionadas"|"magias_selecionadas"|"talentos_selecionados", value:string) =>
    setData(prev => ({...prev,[key]:prev[key].includes(value)?prev[key].filter((x:string)=>x!==value):[...prev[key],value]}));
  const selectedClass = catalog.classes?.find(item => String(item.id) === String(data.classe_id));
  const selectedBackground = catalog.antecedentes?.find(item => String(item.id) === String(data.antecedente_id));
  const classSkills = new Set<string>(selectedClass?.pericias_disponiveis || []);
  const backgroundSkills = new Set<string>(selectedBackground?.pericias || []);
  const availableSkills = (catalog.pericias || []).filter(item =>
    classSkills.has(item.nome) && !backgroundSkills.has(item.nome)
  );

  const submit = async () => {
    setSaving(true); setError("");
    try {
      const payload = {...data,raca_id:Number(data.raca_id),classe_id:Number(data.classe_id),
        antecedente_id:Number(data.antecedente_id)};
      const response = await personagemApi.create(payload);
      localStorage.removeItem("character-draft");
      navigate(`/personagem/${response.data.data.id}`);
    } catch(e) { setError(String(e)); } finally { setSaving(false); }
  };

  const next = () => setStep(v => Math.min(v+1,steps.length-1));
  const back = () => setStep(v => Math.max(v-1,0));

  return (
    <section className="creator-page">
      <aside className="stepper">
        <p className="eyebrow">Assistente de criação</p>
        {steps.map((name,index)=><button key={name} className={`${index===step?"active":""} ${index<step?"done":""}`} onClick={()=>setStep(index)}><span>{index<step?"✓":index+1}</span>{name}</button>)}
      </aside>
      <div className="creator-content">
        {error && <div className="alert">{error}</div>}
        {step===0 && <div className="step-panel"><p className="eyebrow">Etapa 1</p><h1>Identidade do personagem</h1>
          <div className="form-grid"><label>Nome do personagem<input value={data.nome} onChange={e=>set("nome",e.target.value)} placeholder="Eldrin Ventobravo"/></label>
          <label>Nome do jogador<input value={data.nome_jogador} onChange={e=>set("nome_jogador",e.target.value)} /></label>
          <label className="wide">Alinhamento<select value={data.alinhamento} onChange={e=>set("alinhamento",e.target.value)}>{["Leal e Bom","Neutro e Bom","Caótico e Bom","Leal e Neutro","Neutro","Caótico e Neutro","Leal e Mau","Neutro e Mau","Caótico e Mau"].map(x=> <option key={x}>{x}</option>)}</select></label>
          <label className="wide">Aparência<textarea value={data.aparencia} onChange={e=>set("aparencia",e.target.value)} /></label>
          <label className="wide">Personalidade e história<textarea value={data.historia} onChange={e=>set("historia",e.target.value)} /></label></div></div>}

        {step===1 && <CatalogStep title="Escolha sua raça" items={catalog.racas||[]} selected={data.raca_id} onSelect={v=>set("raca_id",v)} />}
        {step===2 && <CatalogStep title="Escolha sua classe" items={catalog.classes||[]} selected={data.classe_id} onSelect={v=>set("classe_id",v)} />}
        {step===3 && <CatalogStep title="Escolha seu antecedente" items={catalog.antecedentes||[]} selected={data.antecedente_id} onSelect={v=>set("antecedente_id",v)} />}

        {step===4 && <div className="step-panel"><p className="eyebrow">Etapa 5</p><h1>Distribuição de atributos</h1>
          <p className="muted">Método padrão: distribua diretamente os valores. O bônus racial é aplicado ao salvar.</p>
          <div className="attribute-grid">{attributeKeys.map(([key,label])=><label className="attribute-input" key={key}><span>{label}</span><input type="number" min="8" max="20" value={data[key]} onChange={e=>set(key,Number(e.target.value))}/><small>Mod. {Math.floor((data[key]-10)/2)>=0?"+":""}{Math.floor((data[key]-10)/2)}</small></label>)}</div></div>}

        {step===5 && <ChoiceStep title="Perícias" subtitle="Selecione as perícias disponíveis para sua classe" items={availableSkills} selected={data.pericias_selecionadas} toggle={v=>toggle("pericias_selecionadas",v)} maxSelections={selectedClass?.quantidade_pericias} />}
        {step===6 && <ChoiceStep title="Equipamentos" subtitle="Escolha itens para começar" items={catalog.equipamentos||[]} selected={data.inventario.map((x:any)=>x.nome)} toggle={v=>setData(prev=>({...prev,inventario:prev.inventario.some((x:any)=>x.nome===v)?prev.inventario.filter((x:any)=>x.nome!==v):[...prev.inventario,{nome:v,quantidade:1,equipado:false}]}))} />}
        {step===7 && <ChoiceStep title="Magias" subtitle="Selecione truques e magias disponíveis" items={catalog.magias||[]} selected={data.magias_selecionadas} toggle={v=>toggle("magias_selecionadas",v)} />}
        {step===8 && <ChoiceStep title="Talentos e características" subtitle="Escolha talentos compatíveis" items={catalog.talentos||[]} selected={data.talentos_selecionados} toggle={v=>toggle("talentos_selecionados",v)} />}
        {step===9 && <div className="step-panel"><p className="eyebrow">Etapa 10</p><h1>Revise sua ficha</h1>
          <div className="review-grid"><Review label="Nome" value={data.nome||"Não informado"} /><Review label="Raça" value={catalog.racas?.find(x=>String(x.id)==String(data.raca_id))?.nome||"Não escolhida"} /><Review label="Classe" value={catalog.classes?.find(x=>String(x.id)==String(data.classe_id))?.nome||"Não escolhida"} /><Review label="Antecedente" value={catalog.antecedentes?.find(x=>String(x.id)==String(data.antecedente_id))?.nome||"Não escolhido"} /></div>
        </div>}
        {step===10 && <div className="step-panel final-panel"><p className="eyebrow">Etapa 11</p><h1>Pronto para a aventura</h1><p>Ao finalizar, os cálculos serão validados pelo servidor e a ficha será criada.</p><button className="button large" disabled={saving||!data.nome||!data.raca_id||!data.classe_id||!data.antecedente_id} onClick={submit}>{saving?"Salvando…":"Finalizar personagem"}</button></div>}

        <div className="step-actions"><button className="button secondary" disabled={step===0} onClick={back}>Voltar</button>{step<10&&<button className="button" onClick={next}>Continuar</button>}</div>
      </div>
    </section>
  );
}

function CatalogStep({title,items,selected,onSelect}: {title:string;items:CatalogItem[];selected:string;onSelect:(v:string)=>void}) {
  return <div className="step-panel"><p className="eyebrow">Escolha</p><h1>{title}</h1><div className="option-grid">{items.map(item=><button key={item.id} className={`option-card ${String(selected)==String(item.id)?"selected":""}`} onClick={()=>onSelect(String(item.id))}><h3>{item.nome}</h3><p>{item.descricao||`Dado de vida: d${item.dado_vida||"?"}`}</p>{item.deslocamento&&<span>{item.deslocamento} pés</span>}</button>)}</div></div>;
}
function ChoiceStep({title,subtitle,items,selected,toggle,maxSelections}:{title:string;subtitle:string;items:CatalogItem[];selected:string[];toggle:(v:string)=>void;maxSelections?:number}) {
  return <div className="step-panel"><p className="eyebrow">{subtitle}</p><h1>{title}</h1>{maxSelections !== undefined && <p className="muted">Escolhidas: {selected.length} de {maxSelections}</p>}<div className="choice-list">{items.map(item=>{const isSelected=selected.includes(item.nome);const isAtLimit=maxSelections !== undefined && selected.length >= maxSelections;return <button className={isSelected?"choice selected":"choice"} key={item.id} disabled={!isSelected&&isAtLimit} onClick={()=>toggle(item.nome)}><span className="choice-check">{isSelected?"✓":""}</span><div><h3>{item.nome}</h3><p>{item.descricao||item.atributo||item.categoria||""}</p></div></button>})}</div></div>;
}
function Review({label,value}:{label:string;value:string}) { return <div><span>{label}</span><strong>{value}</strong></div>; }
