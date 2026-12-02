"""Datos: glosario de IA (términos con definición conjunta y fuentes)."""


GLOSARIO = [
 {
  "n": 1,
  "term": "Modelo Fundacional (Foundation Model)",
  "def": "Un Modelo Fundacional es un modelo de IA a gran escala, preentrenado con enormes volúmenes de datos diversos (generalmente mediante aprendizaje autosupervisado), que sirve como base general y adaptable para construir múltiples aplicaciones especializadas mediante ajuste fino, sin necesidad de entrenar un modelo distinto para cada tarea.",
  "sources": [
   {
    "name": "Flowhunt",
    "text": "Un Modelo de IA Fundacional es un modelo de aprendizaje automático a gran escala entrenado con enormes cantidades de datos que puede adaptarse para realizar una amplia variedad de tareas, sirviendo como base versátil para aplicaciones especializadas en PLN, visión por computadora, robótica y más.",
    "url": "https://www.flowhunt.io/es/glosario/foundation-model/"
   },
   {
    "name": "Wikipedia en español",
    "text": "Un modelo fundacional, o modelo de base, es un modelo de inteligencia artificial entrenado con una gran cantidad de datos de diferentes dominios no etiquetados (generalmente mediante aprendizaje autosupervisado) que da como resultado un modelo que se puede adaptar a una amplia gama de tareas.",
    "url": "https://es.wikipedia.org/wiki/Modelos_fundacionales"
   }
  ]
 },
 {
  "n": 2,
  "term": "Machine Learning (Aprendizaje Automático)",
  "def": "El Machine Learning es un subcampo de la Inteligencia Artificial que utiliza algoritmos capaces de aprender patrones a partir de datos de entrenamiento, mejorando su desempeño con la experiencia sin necesidad de ser programados explícitamente para cada tarea.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "El machine learning es el subconjunto de inteligencia artificial (IA) centrado en algoritmos que pueden \"aprender\" los patrones de los datos de entrenamiento y, posteriormente, hacer inferencias precisas sobre nuevos datos.",
    "url": "https://www.ibm.com/mx-es/think/topics/machine-learning"
   },
   {
    "name": "Solex (blog especializado en IBM Maximo)",
    "text": "El machine learning es una rama de la inteligencia artificial y de la ciencia de la computación, que se enfoca en el uso de datos y algoritmos para imitar la forma en que aprenden los humanos y gradualmente mejorar su eficacia.",
    "url": "https://www.solex.biz/actualidad-ibm-maximo/ibm-maximo-tecnologias-deep-learning-machine-learning/"
   }
  ]
 },
 {
  "n": 3,
  "term": "Deep Learning (Aprendizaje Profundo)",
  "def": "El Deep Learning es una técnica de Machine Learning basada en redes neuronales artificiales de múltiples capas (inspiradas en el cerebro humano), capaz de aprender representaciones complejas directamente de grandes volúmenes de datos.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "El deep learning es un subconjunto de machine learning impulsado por redes neuronales cuyo diseño se inspira en la estructura del cerebro humano. \"Deep learning\" se refiere al entrenamiento de modelos con al menos 4 capas.",
    "url": "https://www.ibm.com/es-es/think/topics/deep-learning"
   },
   {
    "name": "UNIR México",
    "text": "El deep learning o aprendizaje profundo es una rama del aprendizaje automático que permite a las computadoras aprender directamente de los datos a través de redes neuronales profundas.",
    "url": "https://mexico.unir.net/noticias/ingenieria/deep-learning/"
   }
  ]
 },
 {
  "n": 4,
  "term": "Red Neuronal",
  "def": "Una Red Neuronal es un modelo computacional inspirado en el cerebro humano, formado por nodos ('neuronas') organizados en capas interconectadas (entrada, ocultas y salida), que procesan la información para reconocer patrones y generar predicciones.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "Una red neuronal es un modelo de machine learning que apila \"neuronas\" simples en capas y aprende a reconocer patrones a partir de datos para asignar entradas a outputs.",
    "url": "https://www.ibm.com/es-es/think/topics/neural-networks"
   },
   {
    "name": "Wikipedia en español",
    "text": "Una red neuronal artificial es un grupo interconectado de nodos similar a la vasta red de neuronas en un cerebro biológico; consta de unidades o nodos conectados llamados neuronas artificiales, agrupadas normalmente en capas.",
    "url": "https://es.wikipedia.org/wiki/Red_neuronal_artificial"
   }
  ]
 },
 {
  "n": 5,
  "term": "Tokenización (Token)",
  "def": "La Tokenización es el proceso de dividir un texto (u otro tipo de dato) en unidades más pequeñas llamadas tokens —palabras, subpalabras o caracteres—, que los modelos de IA convierten en representaciones numéricas para poder procesarlos y entender el lenguaje.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "Los tokens también aparecen en el procesamiento de lenguaje natural (PLN). En el PLN, un token es una unidad individual de lenguaje, generalmente una palabra o parte de una palabra, que una máquina puede entender.",
    "url": "https://www.ibm.com/mx-es/think/topics/tokenization"
   },
   {
    "name": "Ultralytics",
    "text": "Tokenización es el proceso algorítmico (el verbo) de dividir los datos sin procesar en fragmentos; el token es el resultado obtenido (el sustantivo): el fragmento de datos real —como una palabra, un subsegmento de palabra o un parche de imagen— que se asigna a un vector numérico conocido como embedding.",
    "url": "https://www.ultralytics.com/es/glossary/token"
   }
  ]
 },
 {
  "n": 6,
  "term": "Modelo",
  "def": "Un Modelo es el resultado entrenado de aplicar uno o varios algoritmos a un conjunto de datos; es el programa capaz de recibir nuevas entradas y generar predicciones, decisiones o contenidos de forma autónoma.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "Un modelo de IA es un programa que ha sido entrenado con un conjunto de datos para reconocer determinados patrones o tomar decisiones sin más intervención humana. Los modelos aplican diferentes algoritmos a los datos de entrada para lograr las salidas para las que han sido programados.",
    "url": "https://www.ibm.com/es-es/think/topics/ai-model"
   },
   {
    "name": "IBM Think (algoritmos de machine learning)",
    "text": "En el contexto de la inteligencia artificial, un modelo de IA es cualquier programa que recibe datos de entrada y genera una predicción o decisión sin intervención humana adicional.",
    "url": "https://www.ibm.com/es-es/think/topics/machine-learning-algorithms"
   }
  ]
 },
 {
  "n": 7,
  "term": "Entrenamiento (Training)",
  "def": "El Entrenamiento es el proceso mediante el cual un modelo ajusta iterativamente sus parámetros internos (pesos y sesgos) a partir de datos de ejemplo, con el objetivo de reducir el error y mejorar la precisión de sus predicciones.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "El entrenamiento de modelos es el paso del machine learning en el que se produce el \"aprendizaje\": implica ajustar los parámetros (pesos y sesgos) de un modelo para minimizar una función de pérdida que cuantifica el error de sus resultados.",
    "url": "https://www.ibm.com/mx-es/think/topics/model-training"
   },
   {
    "name": "Alteryx",
    "text": "El entrenamiento de modelos es el proceso de enseñar a un modelo estadístico o de machine learning a reconocer patrones en los datos para que pueda hacer predicciones, aprendiendo de ejemplos históricos.",
    "url": "https://www.alteryx.com/es/glossary/model-training"
   }
  ]
 },
 {
  "n": 8,
  "term": "Datos de entrenamiento",
  "def": "Los Datos de entrenamiento son el conjunto de información (texto, imágenes, números, etc.) que se utiliza para enseñar a un modelo de IA a reconocer patrones, tomar decisiones o generar contenido; su calidad y diversidad determinan directamente el rendimiento del modelo.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "Los datos de entrenamiento son información que se utiliza para enseñar a un modelo de machine learning a hacer predicciones, reconocer patrones o generar contenido. Sin datos de entrenamiento, ni siquiera los algoritmos sofisticados son útiles.",
    "url": "https://www.ibm.com/mx-es/think/topics/training-data"
   },
   {
    "name": "Flowhunt",
    "text": "Los datos de entrenamiento se refieren al conjunto de datos utilizado para instruir algoritmos de IA, permitiéndoles reconocer patrones, tomar decisiones y predecir resultados; deben ser de alta calidad, diversos y estar bien etiquetados.",
    "url": "https://www.flowhunt.io/es/glosario/training-data/"
   }
  ]
 },
 {
  "n": 9,
  "term": "Procesamiento del Lenguaje Natural (PLN / NLP)",
  "def": "El PLN es la rama de la Inteligencia Artificial que combina la lingüística computacional con el machine learning y el deep learning para que las máquinas comprendan, interpreten y generen lenguaje humano, tanto en texto como en voz.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "El procesamiento de lenguaje natural (PLN) es un subcampo de la informática y la inteligencia artificial (IA) que utiliza el machine learning para permitir que las computadoras comprendan y se comuniquen con el lenguaje humano.",
    "url": "https://www.ibm.com/es-es/think/topics/natural-language-processing"
   },
   {
    "name": "Akamai",
    "text": "El procesamiento del lenguaje natural (NLP) es un subcampo de la inteligencia artificial (IA) que facilita la comunicación entre los humanos y las máquinas, permitiendo procesar, analizar y generar lenguaje humano.",
    "url": "https://www.akamai.com/es/glossary/natural-language-processing"
   }
  ]
 },
 {
  "n": 10,
  "term": "Visión por Computadora",
  "def": "La Visión por Computadora es el campo de la IA dedicado a que las máquinas capturen, procesen e interpreten imágenes o videos —mediante algoritmos de deep learning— para identificar objetos, patrones y generar decisiones a partir de la información visual.",
  "sources": [
   {
    "name": "IBM (citado en Brita)",
    "text": "La visión por computadora es un campo de inteligencia artificial (IA) que permite a las computadoras y sistemas derivar información significativa de imágenes digitales, videos y otras entradas visuales, y tomar acciones o hacer recomendaciones basadas en esa información.",
    "url": "https://brita.mx/vision-por-computadora-o-vision-computacion-guia-2021/"
   },
   {
    "name": "Databricks",
    "text": "La visión artificial es un campo de estudio dentro de la informática que se centra en permitir que las máquinas analicen y comprendan la información visual lo más fielmente posible a como lo hacen los seres humanos.",
    "url": "https://www.databricks.com/es/blog/what-is-computer-vision"
   }
  ]
 },
 {
  "n": 11,
  "term": "IA Generativa",
  "def": "La IA Generativa es un tipo de Inteligencia Artificial, basada en modelos de deep learning, capaz de crear contenido original (texto, imágenes, audio, video o código) a partir de patrones aprendidos de grandes cantidades de datos, en respuesta a las instrucciones de un usuario.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "La IA generativa se basa en sofisticados modelos de machine learning denominados algoritmos de modelos de deep learning que simulan los procesos de aprendizaje y toma de decisiones del cerebro humano, creando contenidos originales en respuesta a las peticiones de un usuario.",
    "url": "https://www.ibm.com/es-es/think/topics/generative-ai"
   },
   {
    "name": "IBM (co-es, topics de IA)",
    "text": "La IA generativa se refiere a modelos de aprendizaje profundo que pueden crear contenido original complejo, como texto extenso, imágenes de alta calidad, video o audio realistas, en respuesta a una instrucción o solicitud del usuario.",
    "url": "https://ibm.com/co-es/topics/artificial-intelligence"
   }
  ]
 },
 {
  "n": 12,
  "term": "Gran Modelo de Lenguaje (LLM)",
  "def": "Un Gran Modelo de Lenguaje (LLM) es un modelo de IA entrenado con enormes volúmenes de texto y miles de millones de parámetros, capaz de comprender y generar lenguaje humano prediciendo, de forma estadística, la secuencia de palabras más probable a partir de una entrada (prompt).",
  "sources": [
   {
    "name": "BBVA Innovación",
    "text": "Un LLM (Large Language Model) es un modelo que ha sido entrenado previamente con un conjunto de datos determinados y que tiene la capacidad de generar información; \"gran\" alude a los millones (o miles de millones) de parámetros usados para entrenar el modelo.",
    "url": "https://www.bbva.com/es/innovacion/los-llm-modelos-de-lenguaje-que-son-y-como-funcionan/"
   },
   {
    "name": "USEO",
    "text": "Un LLM calcula las probabilidades de que cierta palabra siga a una cadena de palabras dada previamente; \"guarda\" las sucesiones de palabras encontradas en su entrenamiento para predecir la siguiente palabra a partir de un prompt.",
    "url": "https://useo.es/ia/que-es-llm/"
   }
  ]
 },
 {
  "n": 13,
  "term": "Aprendizaje por Refuerzo (Reinforcement Learning)",
  "def": "El Aprendizaje por Refuerzo es una rama del Machine Learning en la que un agente aprende a tomar decisiones mediante prueba y error, interactuando con un entorno y recibiendo recompensas o penalizaciones, con el objetivo de maximizar la recompensa acumulada a lo largo del tiempo.",
  "sources": [
   {
    "name": "Wikipedia en español",
    "text": "El aprendizaje por refuerzo o aprendizaje reforzado es un área del aprendizaje automático inspirada en la psicología conductista, cuya ocupación es determinar qué acciones debe escoger un agente de software en un entorno dado con el fin de maximizar alguna noción de \"recompensa\" o premio acumulado.",
    "url": "https://es.wikipedia.org/wiki/Aprendizaje_por_refuerzo"
   },
   {
    "name": "IONOS",
    "text": "En el reinforcement learning, un agente interactúa repetidamente con un entorno, recibe recompensas o penalizaciones y ajusta su comportamiento en función de esos resultados, con el objetivo de resolver problemas complejos de forma autónoma, sin reglas predefinidas ni instrucciones humanas explícitas.",
    "url": "https://www.ionos.es/digitalguide/online-marketing/marketing-para-motores-de-busqueda/reinforcement-learning/"
   }
  ]
 },
 {
  "n": 14,
  "term": "RAG (Retrieval-Augmented Generation)",
  "def": "RAG es una técnica que combina un modelo generativo (LLM) con un sistema de búsqueda o recuperación de información externa, permitiendo que el modelo base sus respuestas en datos actualizados y verificables, reduciendo así los errores o alucinaciones.",
  "sources": [
   {
    "name": "Alteryx",
    "text": "La generación aumentada por recuperación (RAG) es una técnica de IA que combina modelos de lenguaje grande con acceso en tiempo real a datos externos; en lugar de depender solo del conocimiento previamente entrenado, la RAG recupera documentos o hechos relevantes durante la generación.",
    "url": "https://www.alteryx.com/es/glossary/retrieval-augmented-generation-rag"
   },
   {
    "name": "Inesdi",
    "text": "RAG (Retrieval Augmented Generation), o generación aumentada por recuperación, es una arquitectura que combina modelos de lenguaje con sistemas de búsqueda para generar respuestas basadas en información externa, consultando una base de conocimiento en tiempo real.",
    "url": "https://www.inesdi.com/blog/que-es-rag/"
   }
  ]
 },
 {
  "n": 15,
  "term": "IA Agéntica (Agentic AI)",
  "def": "La IA Agéntica describe sistemas de IA formados por uno o varios agentes autónomos capaces de interpretar objetivos, planificar acciones, usar herramientas externas y ejecutar tareas de varios pasos con mínima o nula intervención humana.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "La IA agéntica es un sistema compuesto por múltiples agentes de IA cuyas acciones se coordinan u orquestan para llevar a cabo una tarea más compleja o alcanzar un objetivo más ambicioso de lo que podría lograr cualquier agente del sistema por sí solo.",
    "url": "https://www.ibm.com/es-es/think/topics/artificial-intelligence"
   },
   {
    "name": "Bismart",
    "text": "La IA agéntica se refiere a sistemas de inteligencia artificial capaces de actuar como agentes autónomos que interpretan objetivos, planifican acciones y ejecutan tareas para alcanzar resultados específicos, utilizando herramientas, datos y sistemas externos.",
    "url": "https://blog.bismart.com/ia-agentica"
   }
  ]
 },
 {
  "n": 16,
  "term": "Sesgo algorítmico (Bias)",
  "def": "El Sesgo algorítmico es una distorsión sistemática en los resultados de un modelo de IA, originada por datos de entrenamiento desequilibrados, decisiones de diseño del algoritmo o su uso, que puede producir resultados injustos o discriminatorios hacia ciertos grupos.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "El sesgo algorítmico se produce cuando los errores sistemáticos de los algoritmos de machine learning producen resultados injustos o discriminatorios; a menudo refleja o refuerza los prejuicios socioeconómicos, raciales y de género existentes.",
    "url": "https://www.ibm.com/mx-es/think/topics/algorithmic-bias"
   },
   {
    "name": "CORDIS (Comisión Europea)",
    "text": "Las fuentes de sesgo en las decisiones de la IA pueden ser los datos derivados automáticamente, los algoritmos que procesan esos datos o la forma en que se usan las aplicaciones de inteligencia artificial.",
    "url": "https://cordis.europa.eu/project/id/860630/es"
   }
  ]
 },
 {
  "n": 17,
  "term": "Gobernanza de IA (AI Governance)",
  "def": "La Gobernanza de IA es el conjunto de políticas, procesos y controles que dirigen, gestionan y supervisan el desarrollo y uso de los sistemas de IA en una organización, con el fin de garantizar seguridad, transparencia, equidad y cumplimiento normativo.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "El gobierno de la inteligencia artificial (IA) hace referencia a los procesos, normas y controles de seguridad que contribuyen a garantizar que los sistemas de IA sean seguros y éticos, orientando su investigación, desarrollo y aplicación para respetar los derechos humanos.",
    "url": "https://www.ibm.com/es-es/think/topics/ai-governance"
   },
   {
    "name": "KPMG",
    "text": "La gobernanza de la IA permite gestionar sistemáticamente el inventario de modelos de IA de una organización, junto con el seguimiento de riesgos, la automatización del flujo de trabajo, la auditabilidad, la transparencia y la trazabilidad.",
    "url": "https://assets.kpmg.com/content/dam/kpmgsites/mx/pdf/2024/08/Gobierno-de-la-IA-facilitado-por-la-tecnologia.pdf.coredownload.inline.pdf"
   }
  ]
 },
 {
  "n": 18,
  "term": "Alucinación (Hallucination)",
  "def": "Una Alucinación ocurre cuando un modelo de IA (generalmente un LLM) genera información incorrecta, inventada o sin fundamento en sus datos de entrenamiento, presentándola como si fuera verdadera; suele originarse por sesgos o carencias en los datos de entrenamiento y por la complejidad del modelo.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "La alucinación de la IA es un fenómeno en el que, en un modelo de lenguaje de gran tamaño (LLM), a menudo un chatbot de IA generativa o una herramienta de visión artificial, se perciben patrones u objetos inexistentes o imperceptibles, creando resultados que no tienen sentido o son totalmente inexactos.",
    "url": "https://www.ibm.com/es-es/think/topics/ai-hallucinations"
   },
   {
    "name": "Google Cloud",
    "text": "Si los datos de entrenamiento están incompletos, tienen sesgo o son defectuosos, el modelo de IA puede aprender patrones incorrectos, lo que lleva a predicciones inexactas o alucinaciones.",
    "url": "https://cloud.google.com/discover/what-are-ai-hallucinations?hl=es-419"
   }
  ]
 },
 {
  "n": 19,
  "term": "Machine Learning Supervisado / No Supervisado",
  "def": "En el Aprendizaje Supervisado el modelo se entrena con datos etiquetados (entrada-salida conocida) para predecir o clasificar resultados; en el Aprendizaje No Supervisado el modelo trabaja con datos sin etiquetar para descubrir patrones o estructuras ocultas por sí mismo.",
  "sources": [
   {
    "name": "Databricks",
    "text": "El aprendizaje supervisado requiere conjuntos de datos etiquetados y se centra en la predicción y clasificación frente a resultados conocidos; el aprendizaje no supervisado analiza datos no etiquetados para identificar patrones, estructuras o relaciones sin objetivos predefinidos.",
    "url": "https://www.databricks.com/es/blog/supervised-vs-unsupervised-learning"
   },
   {
    "name": "Universidad Europea",
    "text": "El aprendizaje no supervisado es el entrenamiento de modelos con datos sin procesar y sin etiquetar, y no necesita tanta intervención humana comparado con el aprendizaje supervisado, que se basa en datos de entrada y salida etiquetados.",
    "url": "https://universidadeuropea.com/blog/aprendizaje-supervisado-no-supervisado/"
   }
  ]
 },
 {
  "n": 20,
  "term": "Ajuste fino (Fine-tuning)",
  "def": "El Fine-tuning (Ajuste fino) es el proceso de continuar entrenando un modelo de IA ya preentrenado, usando un conjunto de datos más pequeño y específico, con el fin de especializarlo en una tarea o dominio concreto sin necesidad de entrenarlo desde cero.",
  "sources": [
   {
    "name": "IBM Think",
    "text": "El fine-tuning implica técnicas para entrenar aún más un modelo cuyas ponderaciones ya se han actualizado a través de un entrenamiento previo; al utilizar los conocimientos previos del modelo base como punto de partida, el fine-tuning lo adapta entrenándolo en un conjunto de datos más pequeño y específico de la tarea.",
    "url": "https://www.ibm.com/es-es/think/topics/fine-tuning"
   },
   {
    "name": "HubSpot",
    "text": "El ajuste fino es el proceso de reentrenar un modelo de lenguaje ya preentrenado sobre un corpus adicional de datos específicos de un dominio o tarea concreta, con el objetivo de especializar su comportamiento sin necesidad de entrenarlo desde cero.",
    "url": "https://www.hubspot.es/aeo-glossary/fine-tuning"
   }
  ]
 }
]
