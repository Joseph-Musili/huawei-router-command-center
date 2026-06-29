import axios from 'axios';
export const api=axios.create({baseURL:import.meta.env.VITE_API_URL||'/api'});
api.interceptors.request.use(config=>{const token=localStorage.getItem('token'); if(token) config.headers.Authorization=`Bearer ${token}`; return config;});
export type Profile={id:number;name:string;base_url:string;username:string;model_hint?:string;verify_tls:boolean;is_default:boolean;created_at:string};
