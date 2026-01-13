/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./*.{html,js}"],
  theme: {
    extend: {
      colors: {
        primary: 'var(--primary)',
        'primary-dark': '#d61f6b',
        secondary: '#f97316',
        'background-base': '#09090b',
        'background-alt': '#18181b',
        'background-dark': '#000000',
        'surface-card': '#27272a',
        'surface-dark': '#18181b',
        'text-main': '#ffffff',
        'text-sub': '#a1a1aa',
        'border-light': 'rgba(255, 255, 255, 0.1)',
      },
      fontFamily: {
        sans: ['"Noto Sans KR"', 'sans-serif'],
        display: ['"Plus Jakarta Sans"', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
