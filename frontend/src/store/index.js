import { createStore } from 'vuex'
import auth from './modules/auth'
import admin from './modules/admin'
import doctor from './modules/doctor'
import patient from './modules/patient'
import appointment from './modules/appointment'

export default createStore({
  modules: {
    auth,
    admin,
    doctor,
    patient,
    appointment
  }
})