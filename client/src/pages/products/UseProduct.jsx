import React from 'react'
import {useState, useEffect} from 'react'
import axios from 'axios'

const UseProduct = (page=1) => {
    const [products, setProduct] = useState([])
    const [error, setError] = useState(null)
    const [loading, setLoading] = useState(false)
    const [count, setCount] = useState(0)
    const [next, setNext] = useState(null)
    const [previous, setPrevious] = useState(null)

    useEffect(() => {
        const controller = new AbortController()

        const fetchData = async () => {
            setLoading(true)

            try{
                const res = await axios.get('http://127.0.0.1:8000/api/products/', {params: {page}, signal: controller.signal})

                setProduct(res.data.results ?? [])
                setCount(res.data.count ?? 0)
                setNext(res.data.next ?? null)
                setPrevious(res.data.previous ?? null)
            } catch(err){
                if (axios.isCancel(err)) return;

                const message = err.message || 'something went wrong fetching the products'
                setError(message)
            } finally {
                setLoading(false)
            }

        }

        fetchData();

        return () => {
            controller.abort()
        }
        
    }, [page])


    return {products, count, next, previous, error}
}

export default UseProduct
