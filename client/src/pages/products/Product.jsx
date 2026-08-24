import React from 'react'
import UseProduct from './UseProduct'
import {useState} from 'react'
import { GoDotFill } from "react-icons/go";
import { GrCart } from "react-icons/gr";

const Product = () => {
    const [page, setPage] = useState(1)
    const {products, count, next, previous, error} = UseProduct(page)

    const IMAGE_BASE_URL = 'http://127.0.0.1:8000/media/'
    const PAGE_SIZE = 10
    const totalPage = Math.ceil(count / PAGE_SIZE)

    return (
        <div className='flex flex-col items-center justify-center'>
            <div className='flex mx-3 '>
                {/* ******************************************************************** */}

                <div className='w-48 shrink-0 space-y-6 shadow-2xl max-h-[550px] shadow-gray-400 px-2 mt-3 pb-8'>
                    {/* Search */}
                    <input
                        type="text"
                        placeholder="Search..."
                        className='w-full border border-gray-300 rounded px-3 py-2 text-sm'
                    />

                    {/* Category */}
                    <div>
                        <p className='font-semibold mb-2'>Category</p>
                        <div className='space-y-2 text-sm'>
                            <label className='flex items-center gap-2'>
                                <input type="checkbox" defaultChecked />
                                ALL
                            </label>
                            <label className='flex items-center gap-2'>
                                <input type="checkbox" />
                                AUDIO
                            </label>
                            <label className='flex items-center gap-2'>
                                <input type="checkbox" />
                                GAMING
                            </label>
                            <label className='flex items-center gap-2'>
                                <input type="checkbox" />
                                MOBILE
                            </label>
                            <label className='flex items-center gap-2'>
                                <input type="checkbox" />
                                TV
                            </label>
                            <label className='flex items-center gap-2'>
                                <input type="checkbox" />
                                LAPTOP
                            </label>
                            <label className='flex items-center gap-2'>
                                <input type="checkbox" />
                                APPLIANCES
                            </label>
                        </div>
                    </div>

                    {/* Brand */}
                    <div>
                        <p className='font-semibold mb-2'>Brand</p>
                        <select className='w-full border border-gray-300 rounded px-2 py-2 text-sm'>
                            <option>ALL</option>
                            <option>Sony</option>
                            <option>Microsoft</option>
                            <option>Logitech</option>
                            <option>Xiaomi</option>
                        </select>
                    </div>

                    {/* Price Range */}
                    <div>
                        <p className='font-semibold mb-1'>Price Range</p>
                        <p className='text-sm text-gray-500 mb-2'>Price Range: $0 - $5000</p>
                        <input
                            type="range"
                            min="0"
                            max="5000"
                            className='w-full accent-red-500'
                        />
                    </div>

                    {/* Reset */}
                    <button className='bg-red-500 text-white text-sm font-medium px-4 py-2 rounded w-full'>
                        Reset Filters
                    </button>
                </div>

                {/* ******************************************************************** */}

                <div className='mx-3'>
                    <div className='grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 flex-1'>
                        {products.map((item) => (
                            <div key={item.product_id} className='mx-3 my-3 px-2'>
                                <img width={150} src={`${IMAGE_BASE_URL}${encodeURI(item?.image_url[0]?.image_path)}`} alt="" />
                                {/* <div>
                                    {item?.image_url?.map((item) => (
                                        <img src="" alt="" 
                                            key={item.item_path}
                                            height={150}
                                            src={`${IMAGE_BASE_URL}${encodeURI(item.image_path)}`}
                                            className='mx-3 my-3'
                                        />
                                    ))}
                                </div> */}
                                
                                <div className=''>
                                    <div>   
                                        <p className='flex items-center'>{item.product_name}<span><GoDotFill className='text-stone-500'/></span>{item.brand}</p>
                                        <p className='text-emerald-500 font-semibold'>Ksh.{item.price ?? 0} <span className='text-red-300 ml-3  line-through'>Ksh.{item.price * ((2/100), 2) ?? 0}</span></p>
                                    </div>

                                    <div className='flex items-center px-3 cursor-pointer py-1 bg-red-500 text-white rounded font-semibold mt-3'>
                                        <GrCart className='font-bold text-xl'/>
                                        <button className='px-3 py-1 cursor-pointer'>Add to cart</button>
                                    </div>
                                </div>

                            </div>
                        ))}
                    </div>

                    <div className='space-x-2 py-2'>
                        <button onClick={() => setPage(p => p - 1)} disabled={!previous}
                            className='border border-gray-400 px-2 py-1 disabled:opacity-40 rounded'>prev</button>

                        <span>Page {page} of {totalPage} </span>
                        <button onClick={() => setPage(p => p + 1)} disabled={!next}
                            className='border border-gray-400 px-2 py-1 disabled:opacity-40 rounded'>next</button>
                    </div>
                </div>
            </div>

        </div>

       
    )
}

export default Product
