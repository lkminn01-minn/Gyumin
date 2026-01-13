tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        primary: "#ec0e6b",
                        "primary-hover": "#d60c60",
                        "background-dark": "#0f0508", // Even darker base
                        "surface-dark": "#1f0f16",    // Slightly lighter for cards
                        "border-dark": "#3d1f2b"
                    },
                    fontFamily: {
                        display: "Plus Jakarta Sans",
                        body: ["Noto Sans KR", "sans-serif"]
                    },
                    borderRadius: {
                        DEFAULT: "1rem",
                        lg: "1.5rem",
                        xl: "2rem",
                        "2xl": "2.5rem",
                        full: "9999px"
                    },
                    animation: {
                        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
                    }
                }
            }
        };