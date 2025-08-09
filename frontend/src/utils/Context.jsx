import React, { useState, useContext, createContext, useEffect } from "react";
import secureLocalStorage from "react-secure-storage";

// Create a React context for global app state
const Context = createContext()

// ContextProvider component to wrap the app and provide theme state
export const ContextProvider = ({ children }) => {
    // State for app theme (light or dark)
    const [appTheme, setAppTheme] = useState("light")

    // Load theme from secure local storage on mount
    useEffect(() => {
        const theme = secureLocalStorage.getItem('theme')
        setAppTheme(theme)
    }, [])

    // Toggle between light and dark theme and persist to local storage
    const toggleTheme = () => {
        if (appTheme == 'light') {
            setAppTheme('dark')
            secureLocalStorage.setItem('theme', 'dark')
            document.documentElement.classList.add('dark');
        } else {
            setAppTheme('light')
            secureLocalStorage.setItem('theme', 'light')
            document.documentElement.classList.remove('dark');
        }
    }

    return (
        // Provide theme state and toggle function to children
        <Context.Provider value={{ appTheme, toggleTheme }}>
            {children}
        </Context.Provider>
    )
}

// Custom hook to use the Pathmentor context
export const PathmentorContext = () => {
    return useContext(Context)
}