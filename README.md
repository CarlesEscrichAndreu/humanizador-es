# humanizador-es

Skill para Claude que reescribe textos en español que suenan a IA para que suenen a una persona, sin cambiar lo que dicen.

Parte de [blader/humanizer](https://github.com/blader/humanizer), la skill de este tipo más usada (basada en la guía ["Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) de Wikipedia), y la adapta al castellano. Las reglas propias del español no salen de la intuición: cada una se ha probado comparando textos humanos con textos de IA.

## Por qué hacía falta

- **No había una versión en español con respaldo.** Las que existen tienen pocas estrellas y no explican de dónde salen sus reglas.
- **Traducir no sirve.** Escribir en inglés, pasar blader y traducir mete calcos (pasivas, gerundios, posesivos de más, orden inglés), y estropea lo que se acaba de limpiar.
- **Solo una parte de blader se puede trasladar.** Los patrones de estructura (inflar la importancia, el "no es X, es Y", los restos de chatbot) son vicios del modelo y aparecen igual en español. Las listas de palabras ("delve", "tapestry") y las reglas de puntuación inglesas no.

## Método

1. Quedarse con los patrones estructurales de blader y quitar los que dependen del inglés.
2. Escribir los patrones propios del español como hipótesis.
3. Contar cada patrón en textos humanos y en textos de IA. Un patrón se queda solo si es mucho más frecuente en la IA que en los textos humanos **del mismo registro**.

Textos usados (no se publican porque son personales):

| Grupo | Qué es | Palabras |
|---|---|---|
| Humano informal | 22 correos de una misma persona (2019–2026) | 1.900 |
| Humano formal | Un trabajo académico de la misma persona, escrito sin IA en 2023 | 26.600 |
| Claude formal | Dos trabajos académicos redactados enteros por Claude | 5.900 |
| Mensajes de Claude | 54 mensajes de WhatsApp que Claude propuso para un grupo de trabajo | 8.000 |

También se compararon esos 54 mensajes con lo que la persona envió de verdad, para ver qué cambiaba antes de mandarlos.

## Resultados

Frecuencia por cada 1.000 palabras:

| Señal | Humano informal | Humano formal | Claude formal | Mensajes de Claude |
|---|---|---|---|---|
| Dos puntos de revelación ("Es el precio del autoguardado: nadie revisa lo que entra") | 0 | 0,5 | 7,5 | 9,9 |
| Punto y coma | 0 | 0,2 | 9,7 | 4,9 |
| Gerundio tras coma ("…, reduciendo el tiempo") | 0 | 3,9 | 0,3 | 0,1 |
| Pasiva perifrástica ("van a ser descritas") | 0 | 1,5 | 0 | 0 |
| Palabras en -ción | 12 | 31 | 22,5 | 12 |

Además, el 21 % de los párrafos formales de Claude empiezan con una etiqueta ("Limitación. …", "Alternativa descartada: Make."), algo que los textos humanos no hacen.

**Lo que se confirma:** los dos puntos usados para soltar una idea y el punto y coma son los tics más claros de Claude en español, en los dos registros.

**Lo que se descarta:** el gerundio, la pasiva y el estilo lleno de -ción parecían señales de IA comparando con correos, pero el texto académico humano tiene tantos o más que Claude. Dependen del registro, no de quién escribe. Si se usaran como detector, se marcaría como IA cualquier trabajo académico humano.

**Lo que hace la gente al enviar un mensaje redactado por Claude:** quita la mitad de los dos puntos, todos los punto y coma, las etiquetas y las negritas; multiplica por cinco los matices en primera persona ("creo que", "he visto", "no sé muy bien por qué"), y quita lo que no ha comprobado.

## Limitaciones

- La parte de IA es casi toda de Claude, y escrita con instrucciones de ir al grano. La skill está muy afinada para los tics de Claude y casi no ha visto el estilo por defecto de ChatGPT o Gemini (adornos, muletillas, entusiasmo). Esos patrones están en la skill como "probables", sin validar.
- La parte humana es de una sola persona. Puede haber rasgos que sean suyos y no generales.
- Las expresiones regulares del script son aproximadas y tienen falsos positivos. Las cifras de arriba se revisaron a mano.

## Instalación

**Claude (web y app):** descarga la carpeta `skills/humanizador-es` como ZIP y súbela en *Customize > Skills*.

**Claude Code:** copia la carpeta en `~/.claude/skills/humanizador-es/`.

## Uso

Claude la carga solo cuando pides algo que encaja con su descripción ("humaniza este texto", "redáctame un correo que no suene a IA"). Si no salta, nómbrala: "usa humanizador-es en este mensaje".

## Repetir la prueba con tus textos

```bash
python scripts/probar_patrones.py carpeta_textos_humanos carpeta_textos_ia
python scripts/probar_patrones.py carpeta_textos_humanos carpeta_textos_ia --ver "G2 dos puntos de revelación"
```

Cada carpeta lleva ficheros `.txt` o `.md`. El script cuenta cada patrón por cada 1.000 palabras en cada grupo; con `--ver` enseña los aciertos para revisarlos a mano. En `ejemplos/` hay dos correos inventados para probarlo.

## Créditos

- Secciones A–F de la skill: [blader/humanizer](https://github.com/blader/humanizer) v4.0.0, licencia MIT.
- Adaptación al español, método y prueba: Carles Escrich Andreu, con Claude, diciembre de 2026.

Licencia MIT.
