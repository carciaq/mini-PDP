
import { Link } from "react-router-dom";

function Header(){
    return(
        <header className="main-header">
            <h1>mini-PDP</h1>
            <div>
                <nav>
                    <ul className="main-nav">
                        <li><Link className="nav-link" to="/home">Inicio</Link></li>
                        <li><Link className="nav-link" to="/puntos">Puntos</Link></li>
                        <li><Link className="nav-link" to="/retiros">Retirar</Link></li>
                    </ul>
                </nav>
            </div>
        </header>
    );
}

export default Header;