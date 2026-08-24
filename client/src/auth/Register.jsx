import React from 'react'
import {Link} from 'react-router-dom'
import axios from 'axios'
import {useState, useEffect} from 'react'
import { useNavigate } from 'react-router-dom'

const Register = () => {
    const [success, setSuccess] = useState(null)
    const [error, setError] = useState(null)
    const [loading, setLoading] = useState(false)
    const navigate = useNavigate()
    const [formData, setFormData] = useState({
        email: '',
        first_name: '',
        last_name: '',
        password1: '',
        password2: '',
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


        setLoading(true)
        setError(null);
        setSuccess(null);

        try{
            const response = await axios.post('http://127.0.0.1:8000/api/accounts/register/', formData);
            console.log('success: ',response.data)
            setSuccess('Registration Successful!.. Redirecting to Login')

            setFormData({
                email: '',
                first_name: '',
                last_name: '',
                password1: '',
                password2: '',
            });
            
            setTimeout(() => {
                navigate('/'); 
            }, 2000)
            

        } catch(err) {
            console.log('Error during registration!', err?.response?.data)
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

                <form action="" className='flex flex-col items-center justify-center px-3 py-1'>
                    <h1 className='text-center text-3xl font-mono font-semibold mb-3'>Register</h1>

                    <div className='mb-5'>
                        {error && <p className='bg-red-50 text-red-500 rounded px-3 py-1'>{error}</p>}
                        {success && <p className='bg-emerald-50 text-emerald-500 rounded px-3 py-1'>{success}</p>}
                    </div>

                    <div className='space-y-3'>
                        <div className='flex justify-around'>
                            <label htmlFor="" className='w-full font-semibold'>First Name: </label>
                            <input name='first_name' value={formData.first_name} onChange={handleChange} type="text" className='border border-gray-300 rounded px-2 py-1 focus:outline-none' placeholder='First Name' />
                        </div>

                        <div className='flex justify-around'>
                            <label htmlFor="" className='w-full font-semibold'>Last Name: </label>
                            <input name='last_name' value={formData.last_name} onChange={handleChange} type="text" className='border border-gray-300 rounded px-2 py-1 focus:outline-none' placeholder='Last Name' />
                        </div>

                        <div className='flex justify-around'>
                            <label htmlFor="" className='w-full font-semibold'>Email: </label>
                            <input name='email' value={formData.email} onChange={handleChange} type="email" className='border border-gray-300 rounded px-2 py-1 focus:outline-none' placeholder='Email' />
                        </div>

                        <div className='flex justify-around'>
                            <label htmlFor="" className='w-full font-semibold'>Password: </label>
                            <input name='password1' value={formData.password1} onChange={handleChange} type="password" className='border border-gray-300 rounded px-2 py-1 focus:outline-none' placeholder='Password' />
                        </div>

                        <div className='flex justify-around'>
                            <label htmlFor="" className='w-full font-semibold'>Rewrite Password: </label>
                            <input name='password2' value={formData.password2} onChange={handleChange} type="password" className='border ml-3 border-gray-300 rounded px-2 py-1 focus:outline-none' placeholder='Rewrite Password' />
                        </div>
                    </div>

                    <div className='flex w-full flex-col justify-center items-center mt-3'>
                        <button onClick={handleSubmit} className='px-3 py-1 rounded bg-red-500 cursor-pointer w-full font-bold text-white'>{loading ? 'Submitting...' : 'Submit'}</button>
                        <div>
                            <p>Already have an account? <Link to='/'><span className='underline text-blue-500 font-semibold'>Login</span></Link></p>
                        </div>
                    </div>
                    
                </form>
            </div>
        </div>
    )
}

export default Register
