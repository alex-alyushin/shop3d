import { useParams } from 'react-router'

export default function Product() {
    const { id } = useParams()
    return (
        <section className="flex flex-col items-center gap-6 p-6">
            <h1 className="text-3xl font-medium text-heading">Product {id}</h1>
        </section>
    )
}
