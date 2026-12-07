import { Link, Navigate, Route, Routes } from "react-router-dom";
import CharacterList from "./pages/CharacterList";
import CharacterCreator from "./pages/CharacterCreator";
import CharacterSheet from "./pages/CharacterSheet";

export default function App() {
  return (
    <div className="app-shell">
      <header className="topbar">
        <Link to="/" className="brand"><span className="brand-mark">G</span><span>GRIMÓRIO</span></Link>
        <nav><Link to="/">Personagens</Link><Link to="/criar" className="nav-primary">Criar personagem</Link></nav>
      </header>
      <main>
        <Routes>
          <Route path="/" element={<CharacterList />} />
          <Route path="/criar" element={<CharacterCreator />} />
          <Route path="/personagem/:id" element={<CharacterSheet />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </main>
    </div>
  );
}
