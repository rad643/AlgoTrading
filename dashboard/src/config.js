let API_URL = import.meta.env.VITE_API_URL  // read the variable; undefined if it isn't set

if (API_URL === undefined || API_URL === null) {
    API_URL = "http://localhost:8000"   // not set → use the local fallback
}

export { API_URL }