const { io } = require("socket.io-client");
const s = io("https://api.voice.humain.com", { path: "/socket.io", transports: ["websocket"],
  extraHeaders: { "x-api-key": process.env.HUMAIN_VOICE_API_KEY, "Origin": "https://api.voice.humain.com" } });
s.on("connect", () => s.emit("tts_voice_list", {}));
s.on("tts_voice_list_result", (r) => { console.log(JSON.stringify(r, null, 1).slice(0, 6000)); process.exit(0); });
s.on("error", (e) => console.log("ERR", JSON.stringify(e)));
s.on("connect_error", (e) => { console.log("CONNERR", e.message, JSON.stringify(e.data||{})); });
setTimeout(() => { console.log("timeout"); process.exit(1); }, 20000);
