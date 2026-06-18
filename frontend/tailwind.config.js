export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#e7edf5",
        panel: "#111923",
        line: "#263442",
        signal: "#20d9d2",
        alert: "#ff5d6c",
        amber: "#f4b740",
      },
      boxShadow: {
        soft: "0 18px 55px rgba(0, 0, 0, 0.32)",
        glow: "0 0 30px rgba(32, 217, 210, 0.12)",
      },
    },
  },
  plugins: [],
};
