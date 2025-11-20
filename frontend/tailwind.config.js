/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                primary: '#1f77b4',
                important: '#ff6b6b',
                todo: '#4ecdc4',
                newsletter: '#95e1d3',
                spam: '#aaaaaa',
                uncategorized: '#e0e0e0',
            },
        },
    },
    plugins: [],
}
