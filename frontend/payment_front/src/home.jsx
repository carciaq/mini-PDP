import { Link } from "react-router-dom";

function Home() {
  return (
    <div className="home-container">
      <div className="home-card">
        <h2 className="eyebrow">Banca Conrresponsal - mini-PDP</h2>
        <h1>Retiros Seguros de Efectivo</h1>
        <p>Plataforma de registro de retiros para corresponsales bancarios. Cumplimiento automático de reglas de negocio y control de operaciones en tiempo real.</p>
        <div className="home-bttn">
          <Link to="/retiros" className="btn primary">Registrar Retiro</Link>
          <Link to="/puntos" className="btn">Ver Puntos</Link>
        </div>
      </div>
    </div>
  );
}

export default Home;