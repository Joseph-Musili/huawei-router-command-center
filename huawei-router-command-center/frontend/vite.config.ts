import {defineConfig} from 'vite'; import react from '@vitejs/plugin-react'; import {VitePWA} from 'vite-plugin-pwa';
export default defineConfig({plugins:[react(),VitePWA({registerType:'autoUpdate',manifest:{name:'Huawei Router Command Center',short_name:'Router Center',theme_color:'#2563EB',display:'standalone',icons:[]}})],server:{proxy:{'/api':'http://localhost:8000'}}});
