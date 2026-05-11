import React, { useState } from 'react';
import api from './api';

const Retiros = () => {

    const [formData, setFormData] = useState({
        corresponsal: '',
        nombre: '',
        apellido: '',
        email: '',
        numero_cuenta: '',
        contraseña: '',
        monto: 0,
        canal_atencion: ''
    });

    const [loading, setLoading] = useState(false);
    const [message, setMessage] = useState('');

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = async () => {
        try{
            setLoading(true);
            setMessage('');

            const response = await api.post('/retiros', {
                ...formData,
                monto: Number(formData.monto)
            });
            setMessage('Retiro realizado correctamente');
            console.log(response.data);
        }
        catch(error){
            console.error(error);
            if(error.response) {
                setMessage(error.response.data.detail || 'Error al procesar el retiro');
            } 
            else{
                setMessage('Error de conexión con el servidor');
            }
        }
        finally{setLoading(false);}
    };

    return (
        <div className="retiros-container">
            <div className="retiros-card">
                <h1>Realizar Retiro</h1>
                <p>complete los datos para procesar el retiro</p>
                <h3>PUNTO CORRESPONSAL</h3>
                <div className="corresponsal-fields">
                    <input
                        type="text"
                        placeholder="Corresponsal"
                        name="corresponsal"
                        value={formData.corresponsal}
                        onChange={handleChange}
                    />
                    <input
                        type="text"
                        placeholder="Canal de atencion"
                        name="canal_atencion"
                        value={formData.canal_atencion}
                        onChange={handleChange}
                    />
                </div>
                <hr/>
                <div className="cliente-fields">
                    <h3>DATOS DEL CLIENTE</h3>
                    <div className="client-inputs">
                        <input
                            type="text"
                            placeholder="Nombre"
                            name="nombre"
                            value={formData.nombre}
                            onChange={handleChange}
                        />
                        <input
                            type="text"
                            placeholder="Apellido"
                            name="apellido"
                            value={formData.apellido}
                            onChange={handleChange}
                        />
                    </div>
                    <input
                        type="email"
                        placeholder="Email"
                        style={{ width: '100%' }}
                        name="email"
                        value={formData.email}
                        onChange={handleChange}
                    />
                </div>
                <hr />
                <div>
                    <h3>DATOS DE LA CUENTA</h3>
                    <div className="client-inputs">
                        <input
                            type="text"
                            placeholder="Numero de Cuenta"
                            name="numero_cuenta"
                            value={formData.numero_cuenta}
                            onChange={handleChange}
                        />
                        <input
                            type="password"
                            placeholder="Contraseña"
                            name="contraseña"
                            value={formData.contraseña}
                            onChange={handleChange}
                        />
                    </div>
                </div>
                <hr />
                <div>
                    <h3>MONTO DEL RETIRO</h3>
                    <input
                        type="text"
                        placeholder="Monto(COP)"
                        name="monto"
                        value={formData.monto}
                        onChange={handleChange}
                    />
                    <p style={{ margin: '0 0 10px 3px' }}>
                        permitido: $10,000 - $1,000,000
                    </p>
                </div>
                {
                    message &&
                    <p>{message}</p>
                }
                <button
                    className="retiro-btn"
                    onClick={handleSubmit}
                    disabled={loading}
                >
                    {
                        loading
                            ? 'Procesando...'
                            : 'Realizar Retiro'
                    }
                </button>

            </div>
        </div>
    );
}

export default Retiros;