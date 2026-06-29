import {create} from 'zustand';
type State={profileId:number|null;setProfileId:(id:number|null)=>void};
export const useAppStore=create<State>(set=>({profileId:Number(localStorage.getItem('profileId'))||null,setProfileId:id=>{if(id)localStorage.setItem('profileId',String(id));else localStorage.removeItem('profileId');set({profileId:id});}}));
