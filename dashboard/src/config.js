let API_URL = import.meta.env.VITE_API_URL  // read the variable; undefined if it isn't set

if (API_URL === undefined || API_URL === null) {
    API_URL = import.meta.env.DEV ? "http://localhost:8000" : ""   // dev → local API; built → same server as the page
}

export { API_URL }