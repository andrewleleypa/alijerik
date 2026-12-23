import { alternarEntrada } from "../entrada.js";
import { encenderDemo } from "./demo.js";
import { encenderPrecio } from "./precio.js";

alternarEntrada();
encenderDemo(document.querySelector(".demo"));
encenderPrecio(document.querySelector(".plan"));
