import { log } from "./logger.js";
import Java from 'frida-java-bridge';

Java.perform(() => {
    send("123");
});