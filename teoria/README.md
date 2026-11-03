# Programa Doctoral de Frontera en Teoria y Diseno de Algoritmos (1950 — 2027)

> **Catedra de Posgrado y Frontera Cientifica**  
> **Destinatario**: Lucio Romero Mascaro  
> **Proposito**: Proporcionar una inmersion rigurosa, matematica y autodidacta desde los paradigmas fundacionales clasicos de la computacion hasta la frontera de investigacion contemporanea (1950–2027), con 26 unidades tematicas, nivel 6 de barreras estructurales y 442 ejercicios resueltos paso a paso.  
> **Lectura Previa Obligatoria**: Antes de comenzar con cualquier unidad, lee el protocolo psicopedagogico en [`instrucciones.md`](instrucciones.md).

---

## 1. Vision y Filosofia Pedagogica del Corpus Teorico

Los cursos universitarios tradicionales de grado ensenan los hitos algoritmicos desarrollados entre 1950 y 1980: Programacion Dinamica basica (Bellman), Flujo Maximo clasico (Ford-Fulkerson), Algoritmos Greedy (Kruskal, Prim), Programacion Lineal (Simplex de Dantzig), Backtracking con poda, y Teoria de NP-Completitud (Cook-Levin, Karp). 

Sin embargo, los problemas de optimizacion modernos —como el modelado combinatorio con decaimiento de memoria, redes espaciotemporales con inventarios perecederos, asignacion justa de recursos bajo intereses en conflicto, convergencia online en tiempo real contra adversarios adaptativos, flujos continuos en tiempo casi-lineal, la visualizacion geometrica tridimensional a 60 FPS, los expansores de alta dimension (HDX), las barreras estructurales de la complejidad (Relativizacion, Pruebas Naturales, Algebrizacion), la optimizacion cuantica variacional (QAOA/LWE), la verificacion formal mecanizada interactiva en Lean 4 con Teoria de Tipos Homotopica (HoTT), los algoritmos holograficos de Valiant con matchgates, la sintesis reactiva infinita mediante el Teorema del Arbol de Rabin y juegos de paridad de Borel, los algoritmos de grafos dinamicos con la cota cell-probe de Patrascu-Demaine, la geometria tropical sobre semianillos Min-Plus con la refutacion de Hirsch de Allamigeon et al., los embeddings metricos de distorsion logaritmica de Bourgain y arboles FRT, el testeo de propiedades sublineal con estimacion de soporte de Gregory y Paul Valiant, la cuantificacion de incertidumbre libre de distribucion mediante prediccion conforme de Vovk-Candès, la preservacion estricta de privacidad en streams continuos mediante mecanismos de arbol binario con privacidad diferencial $(\epsilon, \delta)$-DP, el aprendizaje por refuerzo inverso de maxima entropia (MaxEnt IRL / GFlowNets / DPO) para descubrir funciones de recompensa latentes, y el analisis topologico de datos (TDA) mediante homologia persistente en complejos de Vietoris-Rips y Laplacianos de Hodge— demandan herramientas teoricas desarrolladas en las ultimas tres decadas (1995–2027).

Este compendio asume que conoces las bases y te traslada directamente a la frontera. Se organiza como un programa de doctorado y post-doctorado autodidacta estructurado en **26 Unidades Monograficas**. Cada unidad contiene:

1. **Genesis Historica y Ruptura Epistemologica**: De que paradigma clasico derivo, que limitacion matematica fundamental provoco su ruptura y que cientifico formalizo el salto.
2. **Fundamentacion Matematica y Modelado Formal**: Definiciones exactas, lemas, teoremas, politopos, divergencias y cotas de aproximacion demostradas paso a paso.
3. **Alfabetizacion Cientifica y Radar de Frontera**: Porcentajes reales de dominio en graduados (<0.005%), seniors en Big Tech (<0.05%) e investigadores doctorales en TCS, junto con advertencias taxativas sobre que problemas ya estan resueltos o son imposibles, para no reinventar la rueda.
4. **Conexiones Epistemologicas**: Mapeo cruzado de como cada unidad se interconecta conceptualmente con las demas.
5. **Estado del Arte (2024 — 2027)**: Papers recientes en los congresos lideres (STOC, FOCS, SODA, NeurIPS, ACM EC, CCC, QIP, POPL, LICS, ITP), estado de conjeturas abiertas y tendencias de investigacion.
6. **Preguntas Interactivas de Autoevaluacion**: Checkpoints conceptuales para verificar la comprension en tiempo real.
7. **Aplicacion Directa al Motor Estilista**: Modelado formal exacto de como dicho paradigma resuelve un subproblema critico del sistema.
8. **Bibliografia Canonica con Enlaces Verificables**: Referencias exactas con autores, anos, DOIs y codigos de arXiv.
9. **Guia de 17 Ejercicios Graduados**: Disenados para resolverse con lapiz y papel en tu cuadernillo personal:
   - **Nivel 0 (2 ejercicios)**: Calentamiento mecanico y calculo directo sobre instancias pequenas.
   - **Nivel 1 (3 ejercicios)**: Modelado formal de una especificacion concreta e induccion estructural.
   - **Nivel 2 (3 ejercicios)**: Demostracion de invariantes y algoritmos constructivos.
   - **Nivel 3 (3 ejercicios)**: Diseno de algoritmos no triviales, cotas asintoticas finas y aproximacion.
   - **Nivel 4 (2 ejercicios)**: Reducciones sutiles, analisis amortizado / funciones de potencial y cotas duales.
   - **Nivel 5 (2 ejercicios)**: Nivel de publicacion cientifica / problemas de paper de conferencia A* (STOC/FOCS/SODA/POPL/LICS).
   - **Nivel 6 (2 ejercicios)**: Barreras estructurales, meta-teoria algoritmica, cotas inferiores incondicionales y conjeturas de frontera absoluta.

---

## 2. Mapa Curricular y Estructura de Unidades

```
[Paradigmas Clasicos 1950-1980]
       │
       ├── Redes de Flujo (Ford-Fulkerson 1956)
       │     ├──► UNIDAD 01: Redes de Flujo Tiempo-Expandidas & Circulaciones Dinamicas
       │     └──► UNIDAD 08: Flujos en Tiempo Casi-Lineal (m^{1+o(1)}), Barreras L1 & Ruteo Oblivioso
       │
       ├── Algoritmos Greedy & Matroides (Rado 1942, Edmonds 1971)
       │     └──► UNIDAD 02: Optimizacion Submodular & Extension Multilineal
       │
       ├── Programacion Dinamica (Bellman 1957)
       │     ├──► UNIDAD 03: Complejidad Parametrizada, Treewidth & Truncamiento Markoviano
       │     └──► UNIDAD 18: Geometria Tropical, Semianillos Min-Plus & Analisis Poliedral de Newton
       │
       ├── Bandidos Estaticos & MDPs (Gittins 1979)
       │     └──► UNIDAD 04: Restless Multi-Armed Bandits & Politicas de Whittle
       │
       ├── Programacion Lineal & Optimizacion Convexa (Dantzig 1947, Karmarkar 1984)
       │     ├──► UNIDAD 05: Programacion Semidefinida (SDP) & Jerarquias Sum-of-Squares (SoS)
       │     └──► UNIDAD 09: Geometria de la Informacion, Descenso de Espejo Optimista (OMD) & Tsallis
       │
       ├── Analisis Competitivo Online (Sleator-Tarjan 1985)
       │     └──► UNIDAD 06: Algoritmos Online de Frontera & Modelos Learning-Augmented
       │
       ├── Geometria Computacional y Fisica de Particulas (Tutte 1963, Barnes-Hut 1986)
       │     └──► UNIDAD 07: Visualizacion 3D de Grafos, Modelos de Fuerzas & Geometria Espectral
       │
       ├── Teoria de Juegos & Economia Microalgoritmica (Nash 1950, Eisenberg-Gale 1959)
       │     └──► UNIDAD 10: Teoria de Juegos Algoritmica, Asignacion Justa (EF1/EFX) & Nash Social Welfare
       │
       ├── Meta-Teoria y Geometria Algebraica de la Complejidad (Cook 1971, Valiant 1979)
       │     ├──► UNIDAD 11: Meta-Complejidad, Complejidad Fina (SETH/3SUM/APSP) & High-Dimensional Expanders
       │     └──► UNIDAD 12: Barreras Estructurales (BGS, Natural Proofs, Algebrizacion) & Algoritmos No-Relativizantes
       │
       ├── Computacion Cuantica y Geometria de Numeros (Feynman 1982, Shor 1994, LLL 1982)
       │     └──► UNIDAD 13: Optimizacion Cuantica (QAOA), Caminatas Cuanticas y Reticulos Euclidianos (LWE/BKZ)
       │
       ├── Logica Constructiva y Demostracion Asistida (Curry-Howard 1969, Voevodsky 2013)
       │     └──► UNIDAD 14: Verificacion Formal en Lean 4, Teoria de Tipos Homotopica (HoTT) & Procesos Concurrentes
       │
       ├── Complejidad Holografica y Pfaffianos (Kasteleyn 1961, Valiant 2004)
       │     └──► UNIDAD 15: Algoritmos Holograficos de Valiant, Matchgates, Grassmann-Plucker & Polinomios de Tutte
       │
       ├── Teoria de Automatas Infinitos y Teoria Descriptiva (Buchi 1962, Rabin 1969, Martin 1975)
       │     └──► UNIDAD 16: Logica Monadica (MSO), Teorema del Arbol de Rabin & Juegos de Borel Cuasi-Polinomiales
       │
       ├── Estructuras de Datos y Modelo Cell-Probe (Yao 1981, Fredman-Saks 1989, Thorup 2001)
       │     └──► UNIDAD 17: Conectividad Dinamica, Euler Tour Trees (HDT) & Cota Inferior Cell-Probe (Patrascu)
       │
       ├── Geometria Metrica y Teoria Cuantitativa de Espacios de Banach (Frechet 1906, Bourgain 1985)
       │     └──► UNIDAD 19: Embeddings Metricos de Bourgain, Arboles FRT & Distorsion Logaritmica
       │
       ├── Teoria del Muestreo y Algoritmos Sublineales (Monte Carlo 1949, Blum-Luby-Rubinfeld 1996)
       │     └──► UNIDAD 20: Property Testing (GGR), Grado Acotado & Estimacion de Soporte de Valiant-Valiant
       │
       ├── Estadistica No Parametrica y Aprendizaje Finitario (Wilks 1941, Vovk 2005)
       │     └──► UNIDAD 21: Prediccion Conforme (Conformal Prediction), Control de Riesgo & Validez Finitaria
       │
       ├── Criptografia y Privacidad de Datos en Streams (Shannon 1949, Dwork-McSherry-Nissim-Smith 2006)
       │     └──► UNIDAD 22: Privacidad Diferencial ($\epsilon, \delta$-DP), Observacion Continua & Pan-Privacidad
       │
       ├── Control Optimo e Inversion de Recompensas (Bellman 1957, Ng-Russell 2000, Ziebart 2008)
       │     └──► UNIDAD 23: Aprendizaje por Refuerzo Inverso (MaxEnt IRL), GFlowNets & DPO
       │
       ├── Topologia Algebraica Computacional (Poincare 1895, Edelsbrunner-Letscher-Zomorodian 2002)
       │     └──► UNIDAD 24: Topologia Algebraica Aplicada, Homologia Persistente & Laplaciano de Hodge
       │
       ├── Algoritmos de Streaming y Bosquejos Lineales (Flajolet-Martin 1985, Alon-Matias-Szegedy 1996)
       │     └──► UNIDAD 25: Bosquejos Lineales (Sketching), Estimadores AMS & Complejidad de Informacion
       │
       └── Geometria Convexo-Discreta y Planos de Corte (Gomory 1958, Chvatal 1973, Lovasz-Schrijver 1991)
             └──► UNIDAD 26: Planos de Corte, Jerarquias de Chvatal-Gomory & Complejidad de Extension
```

---

## 3. Indice Detallado de Unidades

| Unidad | Titulo y Fundamentos Teoricos | Guia de Ejercicios Graduados | Paradigma Base | Foco de Frontera (2024–2027) |
| :---: | :--- | :--- | :--- | :--- |
| **01** | [Fundamentos de Flujos Dinamicos Tiempo-Expandidos](unidad_01_redes_flujo_tiempo_expandidas/fundamentos_flujos_dinamicos_tiempo_expandidos.md) | [Guia de 17 Ejercicios](unidad_01_redes_flujo_tiempo_expandidas/guia_ejercicios_flujos_dinamicos.md) | Redes de Flujo | Dynamic flows over time, holding arcs, Quickest flows, continuous flows (Skutella, Hoeksma). |
| **02** | [Fundamentos de Optimizacion Submodular y Matroides](unidad_02_optimizacion_submodular_matroides/fundamentos_optimizacion_submodular_matroides.md) | [Guia de 17 Ejercicios](unidad_02_optimizacion_submodular_matroides/guia_ejercicios_optimizacion_submodular.md) | Greedy / Matroides | Continuous Greedy, extension multilineal $F(x)$, submodularidad no monotona (Vondrak, Feldman). |
| **03** | [Fundamentos de Dinamica Parametrizada y Treewidth](unidad_03_programacion_dinamica_parametrizada/fundamentos_dinamica_parametrizada_treewidth.md) | [Guia de 17 Ejercicios](unidad_03_programacion_dinamica_parametrizada/guia_ejercicios_dinamica_parametrizada.md) | Programacion Dinamica | Algoritmos FPT, Teorema de Courcelle, compresion de estados bajo decaimiento $\gamma^t$. |
| **04** | [Fundamentos de Restless Bandits e Indices de Whittle](unidad_04_restless_bandits_politicas_whittle/fundamentos_restless_bandits_indices_whittle.md) | [Guia de 17 Ejercicios](unidad_04_restless_bandits_politicas_whittle/guia_ejercicios_restless_bandits_whittle.md) | MDPs / Bandidos | Indexabilidad de Whittle, relajacion lagrangiana de presupuestos dinamicos, limites fluidos (Nino-Mora, Mate). |
| **05** | [Fundamentos de Programacion Semidefinida y Jerarquias SoS](unidad_05_jerarquias_convexas_sdp_sos/fundamentos_programacion_semidefinida_jerarquias_sos.md) | [Guia de 17 Ejercicios](unidad_05_jerarquias_convexas_sdp_sos/guia_ejercicios_sdp_jerarquias_sos.md) | Programacion Lineal | Matrices $X \succeq 0$, Goemans-Williamson, Jerarquia de Lasserre, refutacion de integrality gaps. |
| **06** | [Fundamentos de Algoritmos Online Learning-Augmented](unidad_06_algoritmos_online_predictions/fundamentos_algoritmos_online_learning_augmented.md) | [Guia de 17 Ejercicios](unidad_06_algoritmos_online_predictions/guia_ejercicios_algoritmos_online_predicciones.md) | Algoritmos Online | Framework de Mitzenmacher-Vassilvitskii, trade-off Consistencia vs Robustez ante oraculos de ML. |
| **07** | [Fundamentos de Visualizacion 3D, Laplaciano y Barnes-Hut](unidad_07_visualizacion_grafos_3d_fisica/fundamentos_visualizacion_3d_laplaciano_barnes_hut.md) | [Guia de 17 Ejercicios](unidad_07_visualizacion_grafos_3d_fisica/guia_ejercicios_visualizacion_3d_espectral.md) | Geometria / Graficos | Vector de Fiedler, Octree 3D Barnes-Hut $\mathcal{O}(N \log N)$, GPU instanced rendering y curvas de Bezier. |
| **08** | [Fundamentos de Flujos Casi-Lineales y Barreras L1](unidad_08_flujos_casi_lineales_interior_point/fundamentos_flujos_casi_lineales_m_1_o1.md) | [Guia de 17 Ejercicios](unidad_08_flujos_casi_lineales_interior_point/guia_ejercicios_flujos_casi_lineales.md) | Optimizacion Continua | Chen et al. (FOCS 2022) $m^{1+o(1)}$, $\ell_1$-oblivious dynamic routing, directed Laplacians. |
| **09** | [Fundamentos de Descenso de Espejo y Regularizacion Entropica](unidad_09_geometria_informacion_mirror_descent/fundamentos_mirror_descent_regularizacion_entropica.md) | [Guia de 17 Ejercicios](unidad_09_geometria_informacion_mirror_descent/guia_ejercicios_mirror_descent.md) | Optimizacion Convexa Online | Divergencias de Bregman, Optimistic OMD (Rakhlin-Sridharan), Tsallis 1/2 y arrepentimiento dinamico $V_T$. |
| **10** | [Fundamentos de Teoria de Juegos y Nash Social Welfare](unidad_10_teoria_juegos_nash_social_welfare/fundamentos_teoria_juegos_nash_social_welfare.md) | [Guia de 17 Ejercicios](unidad_10_teoria_juegos_nash_social_welfare/guia_ejercicios_nash_social_welfare.md) | Division Justa / Microeconomia | Garg et al. (STOC 2023) $(4+\epsilon)$-NSW submodular, EF1, EFX, Eisenberg-Gale CEEI. |
| **11** | [Fundamentos de Meta-Complejidad, SETH y HDX](unidad_11_meta_complejidad_complejidad_fina_hdx/fundamentos_meta_complejidad_complejidad_fina_hdx.md) | [Guia de 17 Ejercicios](unidad_11_meta_complejidad_complejidad_fina_hdx/guia_ejercicios_meta_complejidad_hdx.md) | Complejidad Fina / HDX | MCSP, SETH, 3SUM, APSP, Complejos de Ramanujan, Trickle-Down Theorem (Oppenheim 2018). |
| **12** | [Fundamentos de Barreras Estructurales y Algoritmos No-Relativizantes](unidad_12_barreras_estructurales_algoritmos_no_relativizantes/fundamentos_barreras_estructurales_algoritmos_no_relativizantes.md) | [Guia de 17 Ejercicios](unidad_12_barreras_estructurales_algoritmos_no_relativizantes/guia_ejercicios_barreras_estructurales.md) | Meta-Teoria / GCT | BGS 1975, Natural Proofs 1997, Algebrization 2009, Ryan Williams, Mulmuley-Sohoni GCT. |
| **13** | [Fundamentos de Optimizacion Cuantica, QAOA y Reticulos](unidad_13_optimizacion_cuantica_qaoa_reticulos/fundamentos_optimizacion_cuantica_qaoa_reticulos.md) | [Guia de 17 Ejercicios](unidad_13_optimizacion_cuantica_qaoa_reticulos/guia_ejercicios_optimizacion_cuantica.md) | Computacion Cuantica / Lattices | QAOA (Farhi-Hastings), Caminatas de Szegedy, Reduccion LLL/BKZ 2.0 y Learning With Errors (Regev). |
| **14** | [Fundamentos de Verificacion Formal en Lean 4 y HoTT](unidad_14_verificacion_formal_lean4_hott/fundamentos_verificacion_formal_lean4_hott.md) | [Guia de 17 Ejercicios](unidad_14_verificacion_formal_lean4_hott/guia_ejercicios_verificacion_formal_hott.md) | Metodos Formales / HoTT | Calculo de Construcciones Inductivas, Axioma de Univalencia, $\pi$-calculo lineal y redes de Petri temporizadas. |
| **15** | [Fundamentos de Algoritmos Holograficos, Matchgates y Tutte](unidad_15_algoritmos_holograficos_matchgates_tutte/fundamentos_algoritmos_holograficos_matchgates_tutte.md) | [Guia de 17 Ejercicios](unidad_15_algoritmos_holograficos_matchgates_tutte/guia_ejercicios_algoritmos_holograficos.md) | Complejidad de Conteo (#P) | Algoritmos Holograficos de Valiant, Identidades de Grassmann-Plucker, Teorema FKT y Polinomio de Tutte. |
| **16** | [Fundamentos de Logica Monadica (MSO), Rabin y Borel](unidad_16_logica_monadica_teorema_rabin_juegos_borel/fundamentos_logica_monadica_teorema_rabin_juegos_borel.md) | [Guia de 17 Ejercicios](unidad_16_logica_monadica_teorema_rabin_juegos_borel/guia_ejercicios_logica_monadica_rabin.md) | Logica Matematica / Sintesis | Teorema del Arbol de Rabin ($S2S$), Determinacion de Borel de Martin, Juegos de Paridad y Algoritmo Cuasi-Polinomial. |
| **17** | [Fundamentos de Conectividad Dinamica y Cell-Probe](unidad_17_conectividad_dinamica_cell_probe_hdt/fundamentos_conectividad_dinamica_cell_probe.md) | [Guia de 17 Ejercicios](unidad_17_conectividad_dinamica_cell_probe_hdt/guia_ejercicios_conectividad_dinamica.md) | Estructuras de Datos Dinamicas | Euler Tour Trees (HDT), XOR-Cut sampling (KKM), Expansores Dinamicos y Cota Patrascu-Demaine $\Omega(\log n)$. |
| **18** | [Fundamentos de Geometria Tropical y Semianillos Min-Plus](unidad_18_geometria_tropical_semianillos_newton/fundamentos_geometria_tropical_semianillos_newton.md) | [Guia de 17 Ejercicios](unidad_18_geometria_tropical_semianillos_newton/guia_ejercicios_geometria_tropical.md) | Geometria Tropical / Poliedros | Semianillo $(\min, +)$, Teorema de Kapranov, Poliedros de Newton, y Refutacion de Hirsch para Simplex Central. |
| **19** | [Fundamentos de Embeddings Metricos de Bourgain y Arboles FRT](unidad_19_embeddings_metricos_bourgain_frt/fundamentos_embeddings_metricos_bourgain_frt.md) | [Guia de 17 Ejercicios](unidad_19_embeddings_metricos_bourgain_frt/guia_ejercicios_embeddings_metricos.md) | Geometria Metrica / Espacios Normados | Teorema de Bourgain $\mathcal{O}(\log n)$ en $\ell_2$, Arboles FRT 2-HST, cota inferior LLR $\Omega(\log n)$ y conjetura GNRS. |
| **20** | [Fundamentos de Algoritmos Sublineales y Property Testing](unidad_20_algoritmos_sublineales_property_testing_valiant/fundamentos_algoritmos_sublineales_property_testing_valiant.md) | [Guia de 17 Ejercicios](unidad_20_algoritmos_sublineales_property_testing_valiant/guia_ejercicios_algoritmos_sublineales.md) | Teoria del Muestreo / Algoritmos Sublineales | Property Testing denso (GGR $\mathcal{O}(1/\epsilon^4)$) y grado acotado, estimadores de soporte/entropia de Valiant-Valiant $\Theta(n / \log n)$ y cota minimax Wu-Yang. |
| **21** | [Fundamentos de Algoritmos Conformes y Cuantificacion de Incertidumbre](unidad_21_algoritmos_conformes_distribucion_libre/fundamentos_algoritmos_conformes_distribucion_libre.md) | [Guia de 17 Ejercicios](unidad_21_algoritmos_conformes_distribucion_libre/guia_ejercicios_algoritmos_conformes.md) | Estadistica Finitaria / Inferencia Conforme | Vovk (2005), Conformalized Quantile Regression (CQR), Conformal Risk Control, y Teorema de Imposibilidad de Cobertura Condicional. |
| **22** | [Fundamentos de Privacidad Diferencial y Observacion Continua](unidad_22_privacidad_diferencial_observacion_continua/fundamentos_privacidad_diferencial_observacion_continua.md) | [Guia de 17 Ejercicios](unidad_22_privacidad_diferencial_observacion_continua/guia_ejercicios_privacidad_diferencial.md) | Criptografia / Privacidad Diferencial | Dwork et al. ($\epsilon, \delta$-DP), Mecanismo de Arbol Binario en Streams $\mathcal{O}(\log^{1.5} T)$, Pan-Privacidad y Cota de Huellas Dactilares de Bun-Ullman-Vadhan. |
| **23** | [Fundamentos de Aprendizaje por Refuerzo Inverso y MaxEnt](unidad_23_aprendizaje_por_refuerzo_inverso_maxent/fundamentos_aprendizaje_por_refuerzo_inverso_maxent.md) | [Guia de 17 Ejercicios](unidad_23_aprendizaje_por_refuerzo_inverso_maxent/guia_ejercicios_aprendizaje_refuerzo_inverso.md) | Control Optimo Inverso / MDPs | MaxEnt IRL de Ziebart, Ecuacion de Soft Bellman, GFlowNets de Bengio, DPO de Rafailov, y Barrera de Il-Posedness de Amin-Singh. |
| **24** | [Fundamentos de Topologia Algebraica Aplicada y TDA](unidad_24_topologia_algebraica_homologia_persistente/fundamentos_topologia_algebraica_homologia_persistente.md) | [Guia de 17 Ejercicios](unidad_24_topologia_algebraica_homologia_persistente/guia_ejercicios_topologia_algebraica.md) | Topologia Computacional / TDA | Complejos de Vietoris-Rips, Homologia Persistente, Estabilidad de Bottleneck, Laplaciano de Hodge y Barrera Multiparametrica de Carlsson. |
| **25** | [Fundamentos de Algoritmos de Streaming y Bosquejos Lineales](unidad_25_algoritmos_streaming_bosquejos_lineales/fundamentos_algoritmos_streaming_bosquejos_lineales.md) | [Guia de 17 Ejercicios](unidad_25_algoritmos_streaming_bosquejos_lineales/guia_ejercicios_algoritmos_streaming.md) | Algoritmos de Streaming / Sketching | Alon-Matias-Szegedy $F_2$, Indyk $p$-estables, Kane-Nelson Sparse JL, Streaming Robusto Adversarial (Hassidim, Ben-Eliezer). |
| **26** | [Fundamentos de Planos de Corte y Jerarquias CG](unidad_26_planos_corte_jerarquias_chvatal_gomory/fundamentos_planos_corte_jerarquias_chvatal_gomory.md) | [Guia de 17 Ejercicios](unidad_26_planos_corte_jerarquias_chvatal_gomory/guia_ejercicios_planos_corte.md) | Planos de Corte / Poliedros | Chvatal rank, Lovasz-Schrijver $N_+$, Sherali-Adams, y Cota Exponencial de Extension de Rothvoss ($2^{\Omega(n)}$). |
| **TOTAL** | **Corpus Doctoral y Post-Doctoral (26 Modulos)** | **442 Ejercicios Resueltos** | **26 Paradigmas** | **Frontera Absoluta de Teoria y Diseno de Algoritmos (1950–2027)** |

---

## 4. Instrucciones para el Estudio y Uso del Cuadernillo

1. **Lectura de Instrucciones Previas**: Consulta [`instrucciones.md`](instrucciones.md) para internalizar las tecnicas de estudio respaldadas por la ciencia cognitiva (Dual Coding, Retrieval Practice, Interleaving y Metodo Feynman).
2. **Lectura Teorica Activa**: Al leer los documentos de `fundamentos_*.md`, detenete ante cada formula matematica y reproduci los pasos algebraicos en tu cuadernillo antes de avanzar.
3. **Preguntas Interactivas**: Cuando encuentres un bloque interactivo de autoevaluacion, redacta tu respuesta y tu demostracion en el cuadernillo antes de cotejar con la explicacion analitica.
4. **Resolucion de la Guia de Ejercicios**: Cada archivo `guia_ejercicios_*.md` posee 17 problemas rigurosos. Se recomienda abordar los Niveles 0 a 2 para asentar definiciones, los Niveles 3 y 4 para dominar el diseno algoritmico, los Niveles 5 para experimentar el estandar de un paper A* (STOC/FOCS/SODA/POPL/LICS), y los Niveles 6 para comprender las barreras estructurales infranqueables y los problemas abiertos de la meta-teoria computacional.
