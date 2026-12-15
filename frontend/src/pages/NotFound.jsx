import { Link } from "react-router-dom"

export default function NotFound() {
  return (
    <main className="flex-1 flex flex-col justify-center items-center px-4 text-center bg-zinc-900 text-zinc-100">
      <p className="text-7xl font-extrabold text-blue-500">404</p>
      <h1 className="text-2xl font-bold mt-4">Página no encontrada</h1>
      <p className="text-zinc-400 mt-2 max-w-md">
        La ruta que intentas visitar no existe o fue movida.
      </p>
      <div className="flex gap-4 mt-6">
        <Link
          to="/"
          className="bg-blue-600 hover:bg-blue-500 px-5 py-2 rounded font-semibold transition-colors"
        >
          Ir al inicio
        </Link>
        <Link
          to="/videojuegos"
          className="bg-zinc-800 hover:bg-zinc-700 border border-zinc-700 px-5 py-2 rounded font-semibold transition-colors"
        >
          Ver catálogo
        </Link>
      </div>
    </main>
  )
}
