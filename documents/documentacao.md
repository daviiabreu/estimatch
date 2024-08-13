# Documentação Modelo Preditivo - Inteli

## Esti-Match
### StrikersAI
#### Davi Abreu, Isadora Gatto, Júlia Lika, Renan Reis, Marco Ruas, Murilo Oliveira, Vinicius Ibiapina

## Sumário
[1. Introdução](#c1)

[2. Objetivos e Justificativa](#c2)

[3. Metodologia](#c3)

[4. Desenvolvimento e Resultados](#c4)

[5. Conclusões e Recomendações](#c5)

[6. Referências](#c6)

[Anexos](#attachments)


## <a name="c1"></a>1. Introdução

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Este documento apresenta o modelo preditivo desenvolvido pelo grupo StrikersAI, em parceria com a International Business Machines Corporation (IBM). O projeto tem como objetivo criar previsões e análises detalhadas para o futebol brasileiro durante as partidas, proporcionando estatísticas sobre os jogos e enriquecendo a experiência dos espectadores.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sobre o parceiro, a IBM é uma empresa de atuação global, com sede nos Estados Unidos, e líder nos setores de nuvem híbrida, inteligência artificial e consultoria especializada. Operando em mais de 175 países e auxiliando seus clientes a otimizar processos de negócios, reduzir custos e obter uma vantagem competitiva em suas indústrias. A empresa se destaca por integrar soluções tecnológicas completas com profundo conhecimento de negócios, oferecendo serviços personalizados e de alto valor agregado para uma ampla gama de setores industriais.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;No contexto do projeto, o problema apresentado pelo parceiro é a carência de informações estratégicas e previsões precisas durante os jogos, o que limita a experiência dos espectadores e a capacidade de análise. A falta de dados, como as chances de vitória, previsões sobre quem marcará o primeiro gol e projeções do placar final, prejudica a experiência dos telespectadores e impede a obtenção de informações valiosas para todos os envolvidos no evento. No decorrer deste documento, será apresentado de forma detalhada o problema, os objetivos, a solução e as etapas de desenvolvimento do projeto.


## <a name="c2"></a>2. Objetivos e Justificativa
### 2.1 Objetivos


#### Objetivos Gerais:

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;O objetivo geral deste projeto é criar uma solução inovadora que integre modelos preditivos em eventos esportivos, especificamente em partidas de futebol, com o intuito de fornecer previsões detalhadas para o parceiro. Essa solução será utilizada dentro de estádios para melhorar a experiência dos espectadores, fornecer insights estratégicos para equipes técnicas e aumentar o engajamento dos torcedores.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;O objetivo da IBM é atuar no contexto de eventos esportivos, como as partidas de futebol, a antecipação de resultados e a análise de desempenho. A aplicação de modelos preditivos permite que essas previsões sejam feitas com maior precisão, transformando dados históricos e estatísticas em informações valiosas para a tomada de decisões. Este projeto visa desenvolver uma solução preditiva que atenda a essas necessidades, utilizando técnicas avançadas de aprendizado de máquina para fornecer previsões durante os jogos.

#### Objetivos Específicos:
- **Prever o vencedor da partida**: Desenvolver um modelo capaz de analisar dados históricos e probabilidades para prever qual time tem mais chances de ganhar a partida.
- **Identificar o autor do primeiro gol**: Implementar algoritmos que possam prever qual jogador é mais provável de marcar o primeiro gol, com base em desempenho passado e condições de jogo.
- **Determinar o momento do primeiro gol**: Criar previsões sobre em que etapa do jogo o primeiro gol será marcado, utilizando dados temporais e estatísticas de partidas anteriores.
- **Estimativa do placar final**: Desenvolver um modelo preditivo que estime com precisão o placar final da partida, considerando o histórico de desempenho das equipes e jogadores.
- **Visualização das previsões**: Construir um sistema de visualização interativo para apresentar as previsões de maneira clara e acessível, facilitando a compreensão e utilização das informações por parte dos espectadores e analistas.


### 2.2 Proposta de solução

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Para cumprir com os objetivos acima, a proposta de solução consiste no desenvolvimento de um modelo preditivo robusto, baseado em técnicas de aprendizado supervisionado, capaz de analisar dados históricos de partidas e estatísticas dos jogadores para gerar previsões precisas e abrangentes sobre vários aspectos de um jogo de futebol. O modelo será treinado para responder as perguntas cruciais detalhadas nos objetivos específicos.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Para garantir que as previsões sejam úteis e acionáveis, a solução incluirá a criação de um sistema de visualização interativo. Esse sistema irá apresentar os resultados das previsões de maneira clara e intuitiva, facilitando o acesso e a compreensão por parte do parceiro. Além disso, a ferramenta permitirá a realização de análises estratégicas, auxiliando na tomada de decisões tanto no contexto esportivo quanto em possíveis aplicações comerciais. Essa abordagem não apenas atende aos objetivos de melhorar a precisão das previsões em partidas de futebol, mas também aumenta o engajamento dos fãs, oferecendo-lhes uma experiência interativa e informativa durante os jogos.



### 2.3 Justificativa

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A proposta de solução se destaca por sua capacidade de aplicar técnicas avançadas de aprendizado supervisionado para prever com precisão eventos esportivos, um diferencial que atende diretamente às necessidades de clubes de futebol, analistas esportivos e fãs. Ao gerar previsões detalhadas e personalizadas sobre resultados de partidas, desempenhos de jogadores e outros aspectos críticos do jogo, a solução não apenas suporta a tomada de decisões estratégicas, mas também transforma a experiência dos espectadores.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Entre os principais benefícios, destaca-se a possibilidade de oferecer insights valiosos que podem ser utilizados para antecipar estratégias de jogo, o que é crucial tanto para os clubes quanto para os analistas. Além disso, ao envolver os fãs com visualizações interativas e acessíveis, a solução promove um maior engajamento e uma experiência mais rica durante as partidas.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A proposta se diferencia das soluções existentes no mercado pela combinação eficaz de análise preditiva de alta precisão e uma interface de usuário intuitiva, o que proporciona uma vantagem competitiva significativa. Essa abordagem integrada não apenas melhora a acurácia das previsões esportivas, mas também facilita o acesso e a compreensão das informações, tornando-a uma ferramenta indispensável no contexto esportivo moderno.

## <a name="c3"></a>3. Metodologia
```
Descreva a metodologia CRISP-DM e suas etapas de desenvolvimento, 
citando o referencial teórico. Você deve apenas enunciar os 
métodos, sem dizer ainda como eles foram aplicados, nem quais 
resultados foram obtidos.

Remova este bloco ao final
```

## <a name="c4"></a>4. Desenvolvimento e Resultados
### 4.1. Compreensão do Problema
#### 4.1.1. Contexto da indústria 
```
Descreva os principais players, modelos de negócio e tendências acerca 
dos modelos preditivos.

Remova este bloco ao final
```
#### 4.1.2. Análise SWOT 
```
Posicione aqui sua análise SWOT.

Remova este bloco ao final
```

#### 4.1.3. Planejamento Geral da Solução
```
a) quais os dados disponíveis (fonte e conteúdo - exemplo: dados da 
   área de Compras da empresa descrevendo seus fornecedores).
b) qual a solução proposta (pode ser um resumo do texto da Seção 2.2).
c) qual o tipo de tarefa (regressão ou classificação).
d) como a solução proposta deverá ser utilizada.
e) quais os benefícios trazidos pela solução proposta.
f) qual será o critério de sucesso e qual métrica será utilizada 
   para avaliá-lo.

Remova este bloco ao final
```

#### 4.1.4. Value Proposition Canvas
```
Posicione aqui seu canvas.

Remova este bloco ao final
```

#### 4.1.5. Matriz de Riscos
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;A Matriz de Risco é uma ferramenta essencial para a gestão de projetos, ajudando equipes e gestores a identificar, analisar e mitigar potenciais riscos que podem impactá-lo. O objetivo principal é antecipar e reduzir a probabilidade e o impacto de eventos adversos, garantindo que o projeto avance de forma eficiente e dentro dos parâmetros estabelecidos.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Nesta matriz, cada risco é detalhado com uma análise que descreve suas possíveis consequências e um plano de ação projetado para minimizar ou eliminar os efeitos negativos. A identificação dos riscos inclui desde problemas técnicos e operacionais até questões relacionadas à comunicação e ao comprometimento da equipe. Ao implementar estratégias proativas, a matriz permite uma gestão mais eficaz, possibilitando ajustes rápidos e informados ao longo do ciclo do projeto.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;O uso desta ferramenta não só facilita a tomada de decisões mais bem fundamentadas, mas também promove um ambiente de trabalho mais seguro e organizado, contribuindo para a realização bem-sucedida dos objetivos do projeto(Figura X).

<div align="center">
<sub>Figura X - Matriz de Risco do projeto Esti-Match</sub>
<img src="/assets/negocios/matriz.png" width="100%">
<sup>Fonte: Material produzido pelo grupo StrikersAI (2024)</sup>
</div>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dessa forma, a Matriz de Risco proporciona uma abordagem organizada e proativa para gerenciar os riscos associados ao projeto. Por exemplo, para a ameaça de "Falta de Comunicação", a implementação de reuniões regulares e a utilização de ferramentas de comunicação eficazes são cruciais para evitar mal-entendidos e erros, garantindo uma execução mais coordenada e eficiente do projeto. Essas ações ajudam a garantir a execução bem-sucedida do projeto e a satisfação das partes interessadas.



<div align="center">
<sub>Quadro 01 - Matriz de risco detalhada em forma de quadro </sub>
</div>
<br>


| Ameaças                              | Análise do Risco                                                        | Nível de Risco   | Plano de Ação                                                                 |
|--------------------------------------|-------------------------------------------------------------------------|------------------|------------------------------------------------------------------------------|
| Problemas de saúde                   | Pode causar atrasos e comprometer a qualidade do trabalho.               | Baixo            | Buscar comprometimento e atenção aos prazos estabelecidos para evitar atrasos. |
| Falta de comunicação                 | Pode levar a mal-entendidos e erros.                                    | Moderado         | Implementar reuniões regulares e utilizar ferramentas de comunicação eficazes.  |
| Distribuição desigual de trabalho    | Pode causar sobrecarga em alguns membros e inatividade em outros.        | Moderado         | Distribuir tarefas de maneira justa e equilibrada e revisar a carga de trabalho regularmente. |
| Falta de conhecimento técnico        | Pode afetar a qualidade do trabalho e aumentar o tempo de desenvolvimento. | Moderado         | Oferecer treinamentos e recursos para melhorar as habilidades técnicas da equipe. |
| Confidencialidade dos dados           | Risco de vazamento ou acesso não autorizado aos dados sensíveis.         | Alto             | Implementar políticas de segurança e criptografia para proteger os dados.        |
| Falta de comprometimento dos membros do grupo | Pode resultar em atrasos e baixa qualidade no trabalho.                  | Alto             | Estabelecer metas claras e responsáveis para cada membro e promover um ambiente de colaboração. |
| Tratamento errado de dados            | Pode levar a erros nos resultados e impactar a precisão do projeto.      | Alto             | Realizar revisões e validações periódicas dos dados e treinar a equipe em boas práticas. |
| Complexidade dos dados                | Pode aumentar a dificuldade no processamento e análise dos dados.        | Alto             | Dividir os dados em partes menores e mais gerenciáveis e usar ferramentas adequadas para análise. |
| Qualidade dos dados                   | Dados de baixa qualidade podem afetar os resultados e a tomada de decisão. | Muito Alto      | Implementar procedimentos rigorosos de coleta e validação de dados.             |
| Tempo ser insuficiente               | Pode levar a atrasos e comprometer o projeto.                           | Muito Alto      | Planejar prazos realistas e monitorar o progresso continuamente.                |
| Atraso nas entregas das tasks         | Pode impactar o cronograma do projeto e a satisfação do cliente.         | Muito Alto      | Estabelecer prazos realistas e monitorar o progresso das tarefas regularmente.  |
| Vazamento de dados privados           | Pode causar danos à reputação e à privacidade.                           | Muito Alto      | Adotar medidas de segurança rigorosas e realizar auditorias regulares.          |
| Problemas com algoritmo               | Pode afetar a precisão dos resultados e a funcionalidade do projeto.     | Muito Alto      | Realizar testes rigorosos e revisões do algoritmo para garantir sua precisão e desempenho. |

<div align="center">
<sup>Fonte: Material produzido pelo grupo StrikersAI (2024)</sup>
</div>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;De acordo com o quadro acima, a matriz está dividida em Ameaças, onde cada risco é categorizado e avaliado com base na análise de suas possíveis consequências e no nível de risco associado. A coluna "Análise do Risco" descreve o impacto potencial de cada ameaça, enquanto a coluna "Nível de Risco" classifica a gravidade com que essa ameaça pode afetar o projeto. Finalmente, a coluna "Plano de Ação" apresenta estratégias específicas para gerenciar esses riscos de forma eficaz.

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Este formato estruturado facilita a identificação e o gerenciamento proativo dos riscos, assegurando que as medidas adequadas sejam tomadas para minimizar impactos negativos e maximizar a probabilidade de sucesso do projeto. A implementação bem-sucedida da Matriz de Risco ajuda a manter o projeto no caminho certo, contribuindo para a entrega dentro dos prazos e a satisfação das partes interessadas.



#### 4.1.6. Personas
```
Posicione aqui suas Personas (indique se são personas que utilizam o 
modelo e/ou se são afetadas pelo modelo).

Remova este bloco ao final
```

#### 4.1.7. Jornadas do Usuário
```
Posicione aqui seus mapas de jornadas do usuário que utiliza o modelo.

Remova este bloco ao final
```

#### 4.1.8 Política de Privacidade

Última atualização: Agosto de 2024.

**IBM BRASIL-INDÚSTRIA E SERVIÇOS DE INFORMÁTICA LTDA.**

A IBM BRASIL-INDÚSTRIA E SERVIÇOS DE INFORMÁTICA LTDA., pessoa jurídica de direito privado, com sede na Av. Paulista, 726 - 17º andar, conjunto 1707d - Bela Vista - São Paulo, Brasil, 01310-910, inscrita no CNPJ/MF sob o nº 33.372.251/0001-03 (“IBM” ou “nós”), leva a sua privacidade a sério e zela pela segurança e proteção de dados de todos os seus clientes, parceiros, fornecedores e usuários (“Usuários” ou “você”) do site ibm.com/br-pt e qualquer outro site, loja, aplicativo operado pela IBM.

Esta Política de Privacidade (“Política de Privacidade”) destina-se a informá-lo sobre o modo como nós utilizamos e divulgamos informações coletadas em suas visitas à nossa Loja e em mensagens que trocamos com você (“Comunicações”).

AO ACESSAR A LOJA, ENVIAR COMUNICAÇÕES OU FORNECER QUALQUER TIPO DE DADO PESSOAL, VOCÊ DECLARA ESTAR CIENTE E DE ACORDO COM ESTA POLÍTICA DE PRIVACIDADE, A QUAL DESCREVE AS FINALIDADES E FORMAS DE TRATAMENTO DE SEUS DADOS PESSOAIS QUE VOCÊ DISPONIBILIZAR NA LOJA.

Esta Política de Privacidade fornece uma visão geral de nossas práticas de privacidade e das escolhas que você pode fazer, bem como direitos que você pode exercer em relação aos Dados Pessoais tratados por nós. Se você tiver alguma dúvida sobre o uso de Dados Pessoais, entre em contato com ibmidsupport@ibm.com.

Além disso, a Política de Privacidade não se aplica a quaisquer aplicativos, produtos, serviços, site ou recursos de mídia social de terceiros que possam ser oferecidos ou acessados por meio da Loja. O acesso a esses links fará com que você deixe a Loja e possa resultar na coleta ou compartilhamento de informações sobre você por terceiros. Nós não controlamos, endossamos ou fazemos quaisquer representações sobre esses sites de terceiros ou suas práticas de privacidade, que podem ser diferentes das nossas. Recomendamos que você revise a política de privacidade de qualquer site com o qual você interaja antes de permitir a coleta e o uso de seus Dados Pessoais.

Caso você nos envie Dados Pessoais referentes a outras pessoas físicas, você declara ter a competência para fazê-lo e declara ter obtido o consentimento necessário para autorizar o uso de tais informações nos termos desta Política de Privacidade.

### Definições

Para os fins desta Política de Privacidade:

- **“Dados Pessoais”** significa qualquer informação que, direta ou indiretamente, identifique ou possa identificar uma pessoa natural, como por exemplo, nome, CPF, data de nascimento, endereço IP, dentre outros;
- **“Dados Pessoais Sensíveis”** significa qualquer informação que revele, em relação a uma pessoa natural, origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, dado referente à saúde ou à vida sexual, dado genético ou biométrico;
- **“Tratamento de Dados Pessoais”** significa qualquer operação efetuada no âmbito dos Dados Pessoais, por meio de meios automáticos ou não, tal como a coleta, gravação, organização, estruturação, armazenamento, adaptação ou alteração, recuperação, consulta, utilização, divulgação por transmissão, disseminação ou, alternativamente, disponibilização, harmonização ou associação, restrição, eliminação ou destruição. Também é considerado Tratamento de Dados Pessoais qualquer outra operação prevista nos termos da legislação aplicável;
- **“Leis de Proteção de Dados”** significa todas as disposições legais que regulem o Tratamento de Dados Pessoais, incluindo, porém sem se limitar, a Lei nº 13.709/18, Lei Geral de Proteção de Dados Pessoais (“LGPD”).

### Uso de Dados Pessoais

Coletamos e usamos Dados Pessoais para gerenciar seu relacionamento conosco e melhor atendê-lo quando você estiver adquirindo produtos e/ou serviços na Loja, personalizando e melhorando sua experiência. Exemplos de como usamos os dados incluem:

- Viabilizar que você adquira produtos e/ou serviços na Loja;
- Confirmar ou corrigir as informações que temos sobre você;
- Enviar informações que acreditamos ser do seu interesse;
- Personalizar sua experiência de uso da Loja;
- Personalizar o envio de publicidades para você, baseada em seu interesse em nossa Loja;
- Entrar em contato por um número de telefone e/ou endereço de e-mail fornecido. Podemos entrar em contato com você pessoalmente, por mensagem de voz, através de equipamentos de discagem automática, por mensagens de texto (SMS), por e-mail, ou por qualquer outro meio de comunicação que seu dispositivo seja capaz de receber, nos termos da lei e para fins comerciais razoáveis.

Além disso, os Dados Pessoais fornecidos também podem ser utilizados na forma que julgarmos necessária ou adequada:
- Nos termos das Leis de Proteção de Dados;
- Para atender exigências de processo judicial;
- Para cumprir decisão judicial, decisão regulatória ou decisão de autoridades competentes, incluindo autoridades fora do país de residência;
- Para proteger nossas operações;
- Para proteger direitos, privacidade, segurança nossos, seus ou de terceiros;
- Para detectar e prevenir fraude;
- Permitir-nos usar as ações disponíveis ou limitar danos que venhamos a sofrer;
- De outros modos permitidos por lei.

**A NOSSA LOJA NÃO SE DESTINA A PESSOAS COM MENOS DE 18 (DEZOITO) ANOS E PEDIMOS QUE TAIS PESSOAS NÃO NOS FORNEÇAM QUALQUER DADO PESSOAL.**

### Não fornecimento de Dados Pessoais

Você não é obrigado a compartilhar os Dados Pessoais que solicitamos. No entanto, se você optar por não os compartilhar, em alguns casos, não poderemos fornecer a você acesso completo à Loja, alguns recursos especializados ou ser capaz de prestar a assistência necessária ou, ainda, viabilizar a entrega do produto ou prestar o serviço contratado por você.

### Dados coletados

O público em geral poderá navegar na Loja sem necessidade de qualquer cadastro e envio de Dados Pessoais. No entanto, algumas das funcionalidades da Loja poderão depender de cadastro e envio de Dados Pessoais como concluir a compra/contratação do serviço e/ou a viabilizar a entrega do produto/prestação do serviço por nós.

No contato com a Loja, nós podemos coletar:

- **Dados de contato**: Nome, sobrenome, número de telefone, cidade, Estado e endereço de e-mail;
- **Informações que você envia**: Informações que você envia via formulário (dúvidas, reclamações, sugestões, críticas, elogios etc.).

Na navegação geral na Loja, nós poderemos coletar:

- **Dados de localização**: Dados de geolocalização quando você acessa a Loja;
- **Preferências**: Informações sobre suas preferências e interesses em relação aos produtos/serviços (quando você nos diz o que eles são ou quando os deduzimos do que sabemos sobre você);
- **Dados de navegação na Loja**: Informações sobre suas visitas e atividades na Loja, incluindo o conteúdo (e quaisquer anúncios) com os quais você visualiza e interage, informações sobre o navegador e o dispositivo que você está usando, seu endereço IP, sua localização, o endereço do site a partir do qual você chegou. Algumas dessas informações são coletadas usando nossas Ferramentas de Coleta Automática de Dados, que incluem cookies, web beacons e links da web incorporados. Para saber mais, leia como nós usamos Ferramentas de Coleta Automática de Dados no item abaixo;
- **Dados anônimos ou agregados**: Respostas anônimas para pesquisas ou informações anônimas e agregadas sobre como a Loja é usufruída. Durante nossas operações, em certos casos, aplicamos um processo de desidentificação ou pseudonimização aos seus dados para que seja razoavelmente improvável que você seja identificado através do uso desses dados com a tecnologia disponível;
- **Outras informações que podemos coletar**: Outras informações que não revelem especificamente a sua identidade ou que não são diretamente relacionadas a um indivíduo, tais como informações sobre navegador e dispositivo; dados de uso da Loja; e informações coletadas por meio de cookies, pixel tags e outras tecnologias.

A menos que você informe em algum formulário livre preenchido por você, nós não coletamos Dados Pessoais Sensíveis.

### Compartilhamento de Dados Pessoais com terceiros

Nós poderemos compartilhar seus Dados Pessoais:

- Com a(s) empresa(s) parceira(s) que você selecionar ou optar em enviar os seus dados, dúvidas, perguntas etc., bem como com provedores de serviços ou parceiros para gerenciar ou suportar certos aspectos de nossas operações comerciais em nosso nome. Esses provedores de serviços ou parceiros podem estar localizados nos Estados Unidos, na Argentina, no Brasil ou em outros locais globais, incluindo servidores para homologação e produção, e prestadores de serviços de hospedagem e armazenamento de dados, gerenciamento de fraudes, suporte ao cliente, vendas em nosso nome, atendimento de pedidos, personalização de conteúdo, atividades de publicidade e marketing (incluindo publicidade digital e personalizada) e serviços de TI, por exemplo;
- Com terceiros, com o objetivo de nos ajudar a gerenciar a Loja;
-

 Com terceiros, na hipótese de qualquer reorganização, fusão, venda, joint venture, cessão, transferência ou outra disposição de toda ou qualquer parte do nosso negócio, ativos ou ações (inclusive em relação a qualquer falência ou processos semelhantes);
- Para atender a solicitações de autoridades públicas e governamentais, bem como atender a exigências de órgãos regulatórios, processos judiciais ou quando a lei assim o exigir;
- Para outras finalidades, com o seu consentimento específico e prévio.

### Transferência internacional de Dados Pessoais

Devido à natureza global do nosso negócio, é possível que precisemos transferir seus Dados Pessoais para empresas localizadas em outros países, inclusive fora do Brasil, especialmente para servidores de homologação e produção, e prestadores de serviços de hospedagem e armazenamento de dados.

Nestes casos, a IBM tomará as medidas necessárias para assegurar que as suas informações sejam protegidas de acordo com as Leis de Proteção de Dados e em conformidade com esta Política de Privacidade.

### Direitos dos titulares de dados

Respeitamos os direitos de privacidade e proteção de dados e estamos empenhados em cumprir a legislação aplicável. Conforme previsto na LGPD, você tem o direito de:

- Confirmar a existência de Tratamento de Dados Pessoais;
- Acessar seus Dados Pessoais;
- Corrigir Dados Pessoais incompletos, inexatos ou desatualizados;
- Solicitar a anonimização, bloqueio ou eliminação de Dados Pessoais desnecessários, excessivos ou tratados em desconformidade com a legislação;
- Solicitar a portabilidade de seus Dados Pessoais a outro fornecedor de serviço ou produto, mediante requisição expressa e observados os segredos comercial e industrial, de acordo com a regulamentação do órgão controlador;
- Eliminar Dados Pessoais tratados com seu consentimento, na medida do permitido em lei;
- Obter informações sobre as entidades públicas ou privadas com as quais compartilhamos seus Dados Pessoais;
- Obter informações sobre a possibilidade de não fornecer o seu consentimento e sobre as consequências dessa negativa;
- Revogar seu consentimento, quando o Tratamento de Dados Pessoais for baseado no consentimento, na forma da lei.

Caso deseje exercer algum desses direitos, entre em contato com ibmidsupport@ibm.com. Responderemos a sua solicitação conforme exigido pela legislação aplicável.

### Segurança de Dados Pessoais

Implementamos medidas técnicas e organizacionais apropriadas para proteger os Dados Pessoais que coletamos e tratamos. As medidas que usamos são projetadas para fornecer um nível de segurança adequado ao risco de Tratamento de seus Dados Pessoais e incluem procedimentos e diretrizes para assegurar a proteção de seus dados, medidas tecnológicas para mitigar riscos cibernéticos, proteção contra acesso não autorizado, uso indevido e divulgação, bem como medidas de proteção contra perda, alteração ou destruição de Dados Pessoais.

### Retenção de Dados Pessoais

Reteremos seus Dados Pessoais pelo período necessário para cumprir as finalidades para as quais foram coletados, conforme descrito nesta Política de Privacidade, a menos que um período de retenção mais longo seja exigido por lei.

### Ferramentas de Coleta Automática de Dados

Podemos usar cookies, web beacons, pixel tags, log files, objetos locais compartilhados (flash cookies), ferramentas de análise e outras tecnologias de coleta automática de dados para coletar, armazenar e analisar certas informações. Para saber mais sobre como usamos essas tecnologias e como você pode controlá-las, consulte nossa Política de Cookies.

### Mudanças na Política de Privacidade

Podemos alterar esta Política de Privacidade a qualquer momento. Quando o fizermos, publicaremos a Política de Privacidade atualizada na Loja e alteraremos a data da "Última atualização" no topo desta página. Recomendamos que você revise a Política de Privacidade periodicamente para se manter informado sobre como estamos protegendo seus dados.

### Contato

Se você tiver qualquer dúvida sobre esta Política de Privacidade ou nossas práticas de privacidade, entre em contato conosco em ibmidsupport@ibm.com.

**Fico à disposição para quaisquer esclarecimentos adicionais e agradeço pela confiança na IBM.**

### 4.2. Compreensão dos Dados

#### 4.2.1. Exploração de dados
```
Apresentar a estatística descritiva básica de cada coluna, identificar 
se a coluna é numérica ou categórica e pelo menos 3 gráficos para 
visualizar a relação entre colunas escolhidas pelo grupo.

Remova este bloco ao final
```

#### 4.2.2. Pré-processamento dos dados
```
Apresentar quais foram as ações realizadas de limpeza (tratamento de 
missing values e remoção de outliers) e transformação (normalização 
e codificação) das colunas.
Se houverem outliers, cite quais são e qual(is) correção(ões) será(ão) 
aplicada(s).

Remova este bloco ao final
```

#### 4.2.3. Hipóteses
```
Descreva três hipóteses sobre a relação dos dados e o problema.
Justifique cada uma delas. 

Remova este bloco ao final
```

### 4.3. Preparação dos Dados e Modelagem
```
Caso seu projeto seja Modelo Supervisionado, apresentar: 
a) Organização dos dados (conjunto de treinamento, validação e testes)
b) Modelagem para o problema (proposta de features com a explicação 
   completa da linha de raciocínio).
c) Métricas relacionadas ao modelo (pelo menos 3).
d) Apresentar o primeiro modelo candidato, e uma discussão sobre os 
   resultados deste modelo (discussão sobre as métricas para esse 
   modelo candidato).

Caso seu projeto seja Modelo Não-Supervisionado, apresentar:
a) Modelagem para o problema (proposta de features com a explicação 
   completa da linha de raciocínio).
b) Primeiro modelo candidato para o problema.
c) Justificativa para a definição do K do modelo.
d) Escolha de um tipo de sistema de recomendação e a justificativa 
   para essa escolha.

Remova este bloco ao final
```

### 4.4. Comparação de Modelos
```
- Descrever e justificar a escolha da métrica de avaliação dos 
  modelos com base no que é mais importante para o problema ao 
  se medir a qualidade desses modelos;
- Descrever ao menos três modelos candidatos, seus respectivos 
  algoritmos, seus tunings de hiperparâmetros e suas métricas 
  alcançadas;

Remova este bloco ao final
```

### 4.5. Avaliação
```
- Descreva a solução final de modelo preditivo e justifique a escolha. 
  Alinhe sua justificativa com a Seção 4.1, resgatando o entendimento 
  do negócio e das personas, explicando de que formas seu modelo atende 
  os requisitos e definições. 
- Descreva também um plano de contingência para os casos em que o 
  modelo falhar em suas predições.
- Além disso, discuta sobre a explicabilidade do modelo (se aplicável) 
  e realize a verificação de aceitação ou refutação das hipóteses.
- Se aplicável, utilize equações, tabelas e gráficos de visualização 
  de dados para melhor ilustrar seus argumentos. 

Remova este bloco ao final
```

## <a name="c5"></a>5. Conclusões e Recomendações
```
Escreva, de forma resumida, sobre os principais resultados do seu 
projeto e faça recomendações formais ao seu parceiro de negócios em 
relação ao uso desse modelo. Você pode aproveitar este espaço para 
comentar sobre possíveis materiais extras, como um manual de usuário 
mais detalhado na seção “Anexos”. 
Não se esqueça também das pessoas que serão potencialmente afetadas 
pelas decisões do modelo preditivo e elabore recomendações que ajudem 
seu parceiro a tratá-las de maneira estratégica e ética. 

Remova este bloco ao final
```

## <a name="c6"></a>6. Referências
```
Incluir as principais referências de seu projeto, para que seu 
parceiro possa consultar caso ele se interessar em aprofundar.
Não se esqueça de formatar as referências conforme a ABNT.

Remova este bloco ao final
```

## <a name="attachments"></a>Anexos
```
Utilize esta seção para anexar materiais como manuais de usuário, 
documentos complementares que ficaram grandes e não couberam no 
corpo do texto etc.

Remova este bloco ao final
```
