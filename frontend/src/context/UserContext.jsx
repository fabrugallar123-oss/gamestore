import { createContext, useState } from "react";

// eslint-disable-next-line react-refresh/only-export-components
export const UserContext = createContext()

export function UserProvider({ children }) {

    const [user, setUser] = useState({
        nombre: "Tomás",
        admin: true,
    })

    const toggleAdmin = () => {
        setUser((prev) => ({ ...prev, admin: !prev.admin }))
    }

    return (
        <UserContext.Provider value={{ user, toggleAdmin }}>
            {children}
        </UserContext.Provider>
    )
}
