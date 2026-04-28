/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                // ChatGPT inspired palette
                'gpt-dark-bg': '#212121',
                'gpt-sidebar': '#171717',
                'gpt-surface': '#2f2f2f',
                'gpt-border': '#3d3d3d',
                'gpt-text-main': '#ececec',
                'gpt-text-muted': '#b4b4b4',
                'gpt-user-msg': '#2f2f2f',
                'gpt-bot-msg': 'transparent',
                'primary': {
                    DEFAULT: '#10a37f', // OpenAI Green
                    hover: '#1a7f64',
                },
                dark: {
                    bg: '#212121',
                    surface: '#2f2f2f',
                    border: '#3d3d3d',
                    text: '#ececec',
                    muted: '#b4b4b4',
                }
            },
            animation: {
                'fade-in': 'fadeIn 0.2s ease-out',
                'slide-up': 'slideUp 0.3s ease-out',
            },
            keyframes: {
                fadeIn: {
                    '0%': { opacity: '0' },
                    '100%': { opacity: '1' },
                },
                slideUp: {
                    '0%': { transform: 'translateY(10px)', opacity: '0' },
                    '100%': { transform: 'translateY(0)', opacity: '1' },
                }
            },
            maxWidth: {
                '3xl': '48rem',
            }
        },
    },
    plugins: [
        require('@tailwindcss/typography'),
    ],
}
