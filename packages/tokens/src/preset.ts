/**
 * Tailwind CSS v3 preset. Pair with `@chamuka/tokens/tokens.css`.
 *
 * ```ts
 * import chamuka from "@chamuka/tokens/preset";
 * export default { presets: [chamuka], content: ["./src/**\/*.{ts,tsx}", "./node_modules/@chamuka/ui/dist/**\/*.js"] };
 * ```
 */
const fontDisplay = ["Clear Sans", "ui-sans-serif", "system-ui", "sans-serif"];
const fontSans = ["Clear Sans", "ui-sans-serif", "system-ui", "sans-serif"];
const fontMono = ["IBM Plex Mono", "ui-monospace", "monospace"];

const preset = {
  darkMode: ["class", '[data-theme="dark"]'] as ["class", string],
  theme: {
    extend: {
      colors: {
        blue: "#00ADEE",
        green: "#22FF37",
        black: "#000000",
        white: "#FFFFFF",
        ink: "#231F20",
        paper: "#F9F9F9",
        mist: "#ECECEC",
        "blue-deep": "#006A94",
        "green-deep": "#0A7A18",
        success: "#0A7A18",
        warning: "#FFB020",
        danger: "#C8141E",
        info: "#006A94",
        neutral: {
          50: "#F9F9F9",
          100: "#ECECEC",
          200: "#DADADA",
          300: "#C4C2C2",
          400: "#A5A1A2",
          500: "#7D7879",
          600: "#575756",
          700: "#454041",
          800: "#332E2F",
          900: "#231F20",
          950: "#121011",
        },
        background: "var(--background)",
        foreground: "var(--foreground)",
        card: {
          DEFAULT: "var(--card)",
          foreground: "var(--card-foreground)",
        },
        popover: {
          DEFAULT: "var(--popover)",
          foreground: "var(--popover-foreground)",
        },
        primary: {
          DEFAULT: "var(--primary)",
          foreground: "var(--primary-foreground)",
        },
        secondary: {
          DEFAULT: "var(--secondary)",
          foreground: "var(--secondary-foreground)",
        },
        muted: {
          DEFAULT: "var(--muted-bg)",
          foreground: "var(--muted-foreground)",
        },
        accent: {
          DEFAULT: "var(--accent)",
          foreground: "var(--accent-foreground)",
        },
        destructive: {
          DEFAULT: "var(--destructive)",
          foreground: "var(--destructive-foreground)",
        },
        border: "var(--border)",
        input: "var(--input)",
        ring: "var(--ring)",
      },
      fontFamily: {
        display: fontDisplay,
        sans: fontSans,
        mono: fontMono,
      },
      fontSize: {
        display: ["56px", { lineHeight: "64px", fontWeight: "600" }],
        h1: ["40px", { lineHeight: "48px", fontWeight: "600" }],
        h2: ["32px", { lineHeight: "40px", fontWeight: "600" }],
        h3: ["24px", { lineHeight: "32px", fontWeight: "600" }],
        h4: ["20px", { lineHeight: "28px", fontWeight: "500" }],
        body: ["16px", { lineHeight: "24px" }],
        small: ["14px", { lineHeight: "20px" }],
        caption: ["12px", { lineHeight: "16px" }],
        code: ["14px", { lineHeight: "22px" }],
      },
      borderRadius: {
        sm: "4px",
        md: "8px",
        lg: "12px",
        xl: "20px",
      },
      boxShadow: {
        sm: "0 1px 2px rgb(35 31 32 / 0.08)",
        md: "0 8px 20px rgb(35 31 32 / 0.12)",
        lg: "0 18px 40px rgb(35 31 32 / 0.18)",
      },
      transitionDuration: {
        fast: "150ms",
        base: "200ms",
        slow: "300ms",
      },
      zIndex: {
        dropdown: "50",
        sticky: "100",
        overlay: "200",
        modal: "300",
        toast: "400",
        tooltip: "500",
      },
    },
  },
};

export default preset;
