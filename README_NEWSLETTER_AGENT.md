# Agente de Newsletter - Sistema de Análise de Startups

## 📋 Visão Geral

Este sistema implementa um agente inteligente que compara dados de startups entre diferentes períodos e gera newsletters automáticas em formato HTML, destacando as mudanças no ecossistema de startups LATAM.

## 🚀 Funcionalidades Implementadas

### 1. **Ferramenta de Comparação de CSVs** (`csv_comparison_tool.py`)
- Compara dois arquivos CSV (dados antigos vs novos)
- Identifica startups adicionadas, removidas e modificadas
- Analisa mudanças por setor e venture capital
- Gera relatório detalhado em formato JSON

### 2. **Ferramenta de Geração de Newsletter** (`newsletter_generator_tool.py`)
- Converte dados de comparação em newsletter HTML profissional
- Design responsivo e moderno
- Seções organizadas: resumo executivo, novas startups, mudanças, análises
- Métricas visuais e estatísticas detalhadas

### 3. **Agente de Newsletter** (`newsletter_analyst`)
- Agente especializado em análise de dados de startups
- Integrado ao fluxo principal do CrewAI
- Gera newsletters automaticamente após cada pesquisa

### 4. **Interface Streamlit Aprimorada**
- Seção dedicada para visualização de newsletters
- Múltiplas visualizações: preview, resumo, código HTML
- Controles de altura e navegação
- Download e gerenciamento de newsletters
- Detecção automática de newsletters geradas

## 🔧 Como Usar

### 1. **Execução Automática**
```bash
# Execute a aplicação Streamlit
streamlit run app_streamlit.py
```

### 2. **Fluxo de Trabalho**
1. **Pesquisa**: Execute uma pesquisa usando o botão "Executar Pesquisa" ou chat
2. **Processamento**: O sistema automaticamente:
   - Pesquisa VCs latino-americanas
   - Seleciona startups usando critérios do Y Combinator
   - Compara com dados anteriores (`selected_startups_nvidia_inception.csv`)
   - Gera newsletter HTML
3. **Visualização**: A newsletter aparece na seção "Newsletters Geradas"

### 3. **Visualização de Newsletters**
- **Preview**: Visualização completa da newsletter
- **Resumo**: Métricas e estatísticas extraídas
- **Código HTML**: Código fonte para desenvolvimento
- **Download**: Baixar newsletter em HTML
- **Gerenciamento**: Deletar newsletters antigas

## 📊 Estrutura da Newsletter

### Seções Incluídas:
1. **Resumo Executivo**: Métricas principais (total, adicionadas, removidas)
2. **Novas Startups**: Lista de startups adicionadas ao ecossistema
3. **Startups Removidas**: Startups que saíram do ecossistema
4. **Startups Alteradas**: Mudanças em startups existentes
5. **Análise por Setor**: Evolução por categoria de negócio
6. **Análise por VC**: Mudanças por venture capital

### Design Features:
- Layout responsivo e moderno
- Cores e gradientes profissionais
- Cards e métricas visuais
- Código de cores para diferentes tipos de mudanças
- Tipografia clara e legível

## 🛠️ Arquivos Principais

```
src/challenge_nvidia/
├── tools/
│   ├── csv_comparison_tool.py      # Ferramenta de comparação
│   └── newsletter_generator_tool.py # Ferramenta de newsletter
├── config/
│   ├── agents.yaml                 # Configuração do agente
│   └── tasks.yaml                  # Configuração da tarefa
├── crew.py                         # Crew principal atualizado
├── app_streamlit.py                # Interface Streamlit
└── README_NEWSLETTER_AGENT.md      # Esta documentação
```

## 🧪 Testes

### Teste das Ferramentas
```bash
cd src/challenge_nvidia
python test_newsletter_agent.py
```

### Newsletter de Exemplo
```bash
cd src/challenge_nvidia
python create_example_newsletter.py
```

## 📈 Exemplo de Uso

1. **Execute a aplicação**:
   ```bash
   streamlit run app_streamlit.py
   ```

2. **Configure os parâmetros**:
   - Setores: "fintech, healthtech, SaaS"
   - Rounds: "Series A, Seed"

3. **Execute uma pesquisa**:
   - Digite uma mensagem no chat ou clique em "Executar Pesquisa"

4. **Visualize a newsletter**:
   - A newsletter aparecerá automaticamente na seção "Newsletters Geradas"
   - Use as abas para diferentes visualizações
   - Baixe ou gerencie as newsletters

## 🎯 Benefícios

- **Automação**: Newsletter gerada automaticamente após cada pesquisa
- **Análise Detalhada**: Comparação completa entre períodos
- **Visualização Rica**: Interface moderna e intuitiva
- **Insights Acionáveis**: Dados organizados para tomada de decisão
- **Flexibilidade**: Múltiplas formas de visualizar e exportar dados

## 🔮 Próximos Passos

- Integração com APIs de dados em tempo real
- Templates personalizáveis de newsletter
- Envio automático por email
- Dashboard de métricas históricas
- Integração com sistemas de CRM

---

**Desenvolvido para o Challenge NVIDIA - Sistema de Análise de Startups LATAM**
