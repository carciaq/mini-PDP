
import './index.css';
import Home from "./home";
import Retiros from "./retiros";
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import Header from "./global/header";


function App() {
  return ( 
    <BrowserRouter>
      <Header />
      <Routes>
        <Route path="/" element={<Navigate to="/home" replace />} />
        <Route path="/home" element={<Home/>}/>
        <Route path="/retiros" element={<Retiros/>}/>
      </Routes>
    </BrowserRouter>
  );
}

export default App
