import { BrowserRouter, Routes, Route, Link } from 'react-router'
import Main from './pages/Main'
import Product from './pages/Product'
import Profile from './pages/Profile'

export default function App() {
    return (
        <BrowserRouter>
            <nav className="flex justify-center gap-6 p-4">
                <Link to="/" className="text-heading underline">Main</Link>
                <Link to="/product/1" className="text-heading underline">Product</Link>
                <Link to="/profile" className="text-heading underline">Profile</Link>
            </nav>
            <Routes>
                <Route path="/" element={<Main />} />
                <Route path="/product/:id" element={<Product />} />
                <Route path="/profile" element={<Profile />} />
            </Routes>
        </BrowserRouter>
    )
}
