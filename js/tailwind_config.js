tailwind.config = {
    darkMode: 'class',
    theme: {
        extend: {
            colors: {
                primary: 'var(--primary)',
                'primary-dark': 'var(--primary-dark)',
                'primary-hover': 'var(--primary-hover)',
                secondary: 'var(--secondary)',
                'background-base': 'var(--bg-base)',
                'background-alt': 'var(--bg-alt)',
                'background-dark': 'var(--bg-dark)',
                'background-light': 'var(--bg-light)',
                'surface-card': 'var(--surface-card)',
                'surface-dark': 'var(--surface-dark)',
                'card-dark': 'var(--card-dark)',
                'text-main': 'var(--text-main)',
                'text-sub': 'var(--text-sub)',
                'text-muted': 'var(--text-muted)',
                'border-light': 'var(--border-light)',
                'border-dark': 'var(--border-dark)',
                'color-700': 'var(--color-700)',
                'color-800': 'var(--color-800)',
                'color-900': 'var(--color-900)',
                'color-dark': 'var(--color-dark)',
            },
            fontFamily: {
                display: ['Plus Jakarta Sans', 'Noto Sans KR', 'sans-serif'],
                body: ['Noto Sans KR', 'sans-serif'],
            }
        }
    }
}