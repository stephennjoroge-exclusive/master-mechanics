import React from 'react'
import {useState, useEffect} from 'react'
import axios from 'axios'
import { useNavigate, Link } from 'react-router-dom'


const Login = () => {
    const [loading, setLoading] = useState(false)
    const [success, setSuccess] = useState(null)
    const [error, setError] = useState(null)
    const navigate = useNavigate()
    const [formData, setFormData] = useState({
        email: '',
        password: ''
    })

    const handleChange = (e) => {
        setFormData({...formData, [e.target.name]: e.target.value})
    }

    useEffect(() => {
        if (!success && !error) return;

        const timer = setTimeout(() => {
            setSuccess(null)
            setError(null)
        }, 2000);

        return () => clearTimeout(timer)
    }, [success, error])

    const handleSubmit = async(e) => {
        e.preventDefault();
        if (loading){
            return
        }

        setLoading(true);
        setError(null);
        setSuccess(null);

        try{
            const response = await axios.post('http://127.0.0.1:8000/api/accounts/login/', formData);
            console.log('success: ',response.data)
            setSuccess('Login Successful!..')
            localStorage.setItem('accessToken', response.data.tokens.access);
            localStorage.setItem('refreshToken', response.data.tokens.refresh)

            setFormData({
                email: '',
                password: ''
            });
            
            
            setTimeout(() => {
                navigate('/products');
            }, 2000)

        } catch(err) {
            console.log('Error during Login!', err?.response?.data)
            if (err.response && err.response.data){
                Object.keys(err.response.data).forEach(field => {
                    const errorMessages = err.response.data[field];
                    if (errorMessages && errorMessages.length > 0){
                        setError(errorMessages[0])
                    }
                })
            } 
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className='flex min-h-screen items-center justify-center text-gray-700 bg-gradient-to-br from-white via-emerald-50 to-white'>
            <div className=' flex bg-white rounded-2xl shadow-2xl shadow-gray-400 min-w-3xl'>
                <div>
                    <img src='/orange.jpg' alt="" className='rounded-l-xl' />
                </div>

                <form action="" onSubmit={handleSubmit} className='flex flex-col items-center justify-center px-3 py-1'>
                    <h1 className='text-center text-3xl font-mono font-semibold mb-3'>Login</h1>

                    <div className='mb-5'>
                        {error && <p className='bg-red-50 text-red-500 rounded px-3 py-1'>{error}</p>}
                        {success && <p className='bg-emerald-50 text-emerald-500 rounded px-3 py-1'>{success}</p>}
                    </div>

                    <div className='space-y-3'>
                        <div className='flex justify-around'>
                            <label htmlFor="" className='w-full font-semibold'>Email: </label>
                            <input name='email' value={formData.email} onChange={handleChange} type="email" className='border border-gray-300 rounded px-2 py-1 focus:outline-none' placeholder='Email' />
                        </div>

                        <div className='flex justify-around'>
                            <label htmlFor="" className='w-full font-semibold'>Password: </label>
                            <input name='password' value={formData.password} onChange={handleChange} type="password" className='ml-3 border border-gray-300 rounded px-2 py-1 focus:outline-none' placeholder='Password' />
                        </div>
                    </div>

                    <div className='flex w-full flex-col justify-center items-center mt-3'>
                        <button onClick={handleSubmit} className='px-3 py-1 rounded bg-red-500 cursor-pointer w-full font-bold text-white'>{loading ? 'Submitting...' : 'Submit'}</button>
                        <div>
                            <p>Dont have an account? <Link to='/register'><span className='underline text-blue-500 font-semibold'>Register</span></Link></p>
                        </div>
                    </div>
                    
                </form>
            </div>
        </div>
    )
}

export default Login
