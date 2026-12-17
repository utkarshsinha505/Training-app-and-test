/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        sap: {
          blue: "#0070F2",
          blueDark: "#0057C2",
          blueLight: "#EAF4FF",
          navy: "#1D2D3E",
          slate: "#5B738B",
          border: "#D9E0E6",
          surface: "#F5F6F7",
          pass: "#107E3E",
          fail: "#BB0000",
          warn: "#E76500",
        },
      },
      fontFamily: {
        sans: [
          '"72"',
          '"Inter"',
          "-apple-system",
          "BlinkMacSystemFont",
          '"Segoe UI"',
          "Roboto",
          "sans-serif",
        ],
      },
    },
  },
  plugins: [],
};
