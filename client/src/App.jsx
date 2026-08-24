import React from 'react'
import Product from './pages/products/Product'
import {BrowserRouter as Router, Routes, Route} from 'react-router-dom'
import Login from './auth/Login'
import Register from './auth/Register'

const App = () => {
    return (
        <Router>    
            <Routes>
                <Route path='/' element={<Login/>} />
                <Route path='/register' element={<Register/>} />

                <Route path='/products' element={<Product/>} />
            </Routes>
        </Router>
    )
}

export default App
