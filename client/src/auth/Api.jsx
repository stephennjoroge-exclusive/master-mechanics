import axois from 'axios'

const api = axois.create(baseURL = 'http://127.0.0.1:8000/api/')

api.interceptors.request.use((config) => {
    const token = localstorage.getItem('accessToken')

    if (token) {
        config.headers.Authorization = `Bearer ${token}`
    }

    return config
})

export default api