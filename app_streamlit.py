import os
import json
import streamlit as st
import pandas as pd
from datetime import datetime
from challenge_nvidia.crew import ChallengeNvidia
import glob
import base64
try:
	from dotenv import load_dotenv  # type: ignore
	load_dotenv()
except Exception:
	pass

st.set_page_config(page_title="VC Research - LATAM", page_icon="🔎", layout="centered")
st.title("VC Research - LATAM 🔎")

# Quick sanity check for required API key used by crewai_tools WebsiteSearchTool
api_key_present = bool(os.getenv("OPENAI_API_KEY"))
if not api_key_present:
	st.warning("OPENAI_API_KEY não encontrado no ambiente (.env). As ferramentas de pesquisa web podem falhar sem isso.")

with st.sidebar:
	st.header("Parâmetros")
	sectors = st.text_input("Setores prioritários (ex.: fintech, healthtech)", value="fintech, SaaS")
	rounds = st.text_input("Rounds (ex.: Series A, Seed)", value="Series A")
	current_year = str(datetime.now().year)
	st.caption(f"Ano atual: {current_year}")
	
	# Botão para executar pesquisa
	run_research = st.button("🔍 Executar Pesquisa", type="primary", use_container_width=True)

st.write("Converse e defina o escopo. Quando estiver pronto, clique em Executar Pesquisa.")

st.markdown("---")

# Seção para exibir CSVs gerados
st.subheader("📊 Planilhas Geradas")
csv_files = glob.glob("*.csv") + glob.glob("**/*.csv", recursive=True)
csv_files = [f for f in csv_files if "startup" in f.lower() or "nvidia" in f.lower()]

if csv_files:
	selected_csv = st.selectbox("Selecione um arquivo CSV para visualizar:", csv_files)
	
	if selected_csv and os.path.exists(selected_csv):
		try:
			df = pd.read_csv(selected_csv)
			st.success(f"✅ Arquivo carregado: {selected_csv}")
			
			# Estatísticas básicas
			col1, col2, col3 = st.columns(3)
			with col1:
				st.metric("Total de Startups", len(df))
			with col2:
				st.metric("Colunas", len(df.columns))
			with col3:
				st.metric("VCs Únicos", df['vc_name'].nunique() if 'vc_name' in df.columns else "N/A")
			
			# Exibir tabela
			st.dataframe(df, use_container_width=True)
			
			# Download button
			csv_data = df.to_csv(index=False)
			st.download_button(
				label="📥 Download CSV",
				data=csv_data,
				file_name=selected_csv,
				mime="text/csv"
			)
			
		except Exception as e:
			st.error(f"Erro ao carregar CSV: {e}")
else:
	st.info("Nenhum arquivo CSV encontrado. Execute uma pesquisa para gerar dados.")

st.markdown("---")

# Seção para exibir newsletters geradas
st.subheader("📰 Newsletters Geradas")

# Buscar newsletters em todos os diretórios
newsletter_files = []
for pattern in ["*.html", "**/*.html"]:
    newsletter_files.extend(glob.glob(pattern, recursive=True))

# Filtrar apenas arquivos de newsletter
newsletter_files = [f for f in newsletter_files if any(keyword in f.lower() for keyword in ["newsletter", "analysis", "report"])]

if newsletter_files:
    # Ordenar por data de modificação (mais recente primeiro)
    newsletter_files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
    
    # Interface para seleção de newsletter
    col1, col2 = st.columns([3, 1])
    
    with col1:
        selected_newsletter = st.selectbox(
            "Selecione uma newsletter para visualizar:", 
            newsletter_files,
            format_func=lambda x: f"{os.path.basename(x)} ({datetime.fromtimestamp(os.path.getmtime(x)).strftime('%d/%m/%Y %H:%M')})"
        )
    
    with col2:
        if st.button("🔄 Atualizar Lista", help="Atualizar lista de newsletters"):
            st.rerun()
    
    if selected_newsletter and os.path.exists(selected_newsletter):
        try:
            with open(selected_newsletter, 'r', encoding='utf-8') as f:
                newsletter_content = f.read()
            
            # Informações da newsletter
            file_stats = os.stat(selected_newsletter)
            file_size = file_stats.st_size
            file_date = datetime.fromtimestamp(file_stats.st_mtime)
            
            # Header com informações
            st.success(f"✅ Newsletter carregada: {os.path.basename(selected_newsletter)}")
            
            # Métricas da newsletter
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Tamanho", f"{file_size:,} bytes")
            with col2:
                st.metric("Data", file_date.strftime("%d/%m/%Y"))
            with col3:
                st.metric("Hora", file_date.strftime("%H:%M"))
            with col4:
                # Contar seções na newsletter
                sections = newsletter_content.count('<h2>')
                st.metric("Seções", sections)
            
            # Tabs para diferentes visualizações
            tab1, tab2, tab3 = st.tabs(["📄 Visualização", "📊 Resumo", "📝 Código HTML"])
            
            with tab1:
                # Exibir newsletter em iframe com controles
                st.markdown("### Preview da Newsletter")
                
                # Controles de altura
                height_option = st.selectbox(
                    "Altura da visualização:",
                    [600, 800, 1000, 1200],
                    index=1,
                    help="Ajuste a altura para melhor visualização"
                )
                
                # Exibir newsletter
                st.components.v1.html(newsletter_content, height=height_option, scrolling=True)
            
            with tab2:
                # Extrair resumo da newsletter
                st.markdown("### Resumo da Newsletter")
                
                # Extrair estatísticas básicas do HTML
                import re
                
                # Contar startups adicionadas
                added_count = newsletter_content.count('Novas Startups no Ecossistema')
                removed_count = newsletter_content.count('Startups Removidas do Ecossistema')
                changed_count = newsletter_content.count('Startups com Alterações')
                
                # Métricas resumidas
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Novas Startups", added_count, help="Seções sobre novas startups")
                with col2:
                    st.metric("Startups Removidas", removed_count, help="Seções sobre startups removidas")
                with col3:
                    st.metric("Startups Alteradas", changed_count, help="Seções sobre startups com mudanças")
                
                # Extrair texto das seções principais
                st.markdown("#### Conteúdo Principal")
                
                # Extrair texto entre tags h2
                h2_sections = re.findall(r'<h2[^>]*>(.*?)</h2>', newsletter_content, re.DOTALL)
                for i, section in enumerate(h2_sections, 1):
                    # Limpar HTML tags
                    clean_section = re.sub(r'<[^>]+>', '', section)
                    st.markdown(f"**{i}. {clean_section.strip()}**")
            
            with tab3:
                # Mostrar código HTML
                st.markdown("### Código HTML da Newsletter")
                st.code(newsletter_content, language="html")
            
            # Botões de ação
            st.markdown("---")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                # Download button para newsletter
                st.download_button(
                    label="📥 Download Newsletter HTML",
                    data=newsletter_content,
                    file_name=os.path.basename(selected_newsletter),
                    mime="text/html",
                    use_container_width=True
                )
            
            with col2:
                # Botão para abrir em nova aba
                if st.button("🔗 Abrir em Nova Aba", use_container_width=True):
                    st.markdown(f'<a href="data:text/html;base64,{base64.b64encode(newsletter_content.encode()).decode()}" target="_blank">Abrir Newsletter</a>', unsafe_allow_html=True)
            
            with col3:
                # Botão para deletar newsletter
                if st.button("🗑️ Deletar Newsletter", use_container_width=True, type="secondary"):
                    try:
                        os.remove(selected_newsletter)
                        st.success("Newsletter deletada com sucesso!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Erro ao deletar newsletter: {e}")
            
        except Exception as e:
            st.error(f"Erro ao carregar newsletter: {e}")
            st.exception(e)
else:
    st.info("📭 Nenhuma newsletter encontrada. Execute uma pesquisa para gerar dados e newsletters.")
    
    # Mostrar instruções
    with st.expander("ℹ️ Como gerar newsletters"):
        st.markdown("""
        Para gerar newsletters automaticamente:
        
        1. **Execute uma pesquisa** usando o botão "Executar Pesquisa" ou digite uma mensagem no chat
        2. **O sistema automaticamente**:
           - Pesquisará VCs latino-americanas
           - Selecionará startups usando critérios do Y Combinator
           - Comparará com dados anteriores
           - Gerará uma newsletter em HTML
        3. **As newsletters aparecerão** nesta seção automaticamente
        
        **Dica**: As newsletters são salvas com timestamp para facilitar a identificação.
        """)

st.markdown("---")

if "messages" not in st.session_state:
	st.session_state.messages = []

# Chat input / display
for role, content in st.session_state.messages:
	with st.chat_message(role):
		st.markdown(content)

user_input = st.chat_input("Digite sua mensagem...")

def run_crew_with_params(sectors_value: str, rounds_value: str, extra_prompt: str) -> dict:
	inputs = {
		"topic": extra_prompt or "Pesquisa de VCs",
		"current_year": current_year,
		"sectors": sectors_value,
		"rounds": rounds_value,
	}
	crew = ChallengeNvidia().crew()
	result = crew.kickoff(inputs=inputs)
	
	# Verificar se foi gerada uma newsletter e salvá-la
	newsletter_saved = False
	if result:
		# Se o resultado é uma string contendo HTML
		if isinstance(result, str) and ("<!DOCTYPE html>" in result or "<html" in result):
			timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
			newsletter_filename = f"newsletter_startups_{timestamp}.html"
			with open(newsletter_filename, 'w', encoding='utf-8') as f:
				f.write(result)
			st.success(f"📰 Newsletter salva como: {newsletter_filename}")
			newsletter_saved = True
		
		# Se o resultado é um objeto com tasks, verificar se alguma task gerou newsletter
		elif hasattr(result, 'tasks') and result.tasks:
			for task in result.tasks:
				if hasattr(task, 'output') and task.output:
					output_str = str(task.output)
					if "<!DOCTYPE html>" in output_str or "<html" in output_str:
						timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
						newsletter_filename = f"newsletter_startups_{timestamp}.html"
						with open(newsletter_filename, 'w', encoding='utf-8') as f:
							f.write(output_str)
						st.success(f"📰 Newsletter salva como: {newsletter_filename}")
						newsletter_saved = True
						break
	
	# Adicionar informação sobre newsletter no resultado
	result_dict = {"result": result}
	if newsletter_saved:
		result_dict["newsletter_generated"] = True
		result_dict["message"] = "Pesquisa concluída e newsletter gerada com sucesso!"
	else:
		result_dict["newsletter_generated"] = False
		result_dict["message"] = "Pesquisa concluída. Nenhuma newsletter foi gerada."
	
	return result_dict

if user_input:
	# Adicionar mensagem do usuário
	st.session_state.messages.append({"role": "user", "content": user_input})
	
	# Executar pesquisa automaticamente
	with st.chat_message("assistant"):
		with st.spinner("Executando pesquisa com agentes..."):
			try:
				output = run_crew_with_params(sectors, rounds, user_input)
				
				# Mensagem baseada no resultado
				if output.get("newsletter_generated", False):
					st.success("✅ Pesquisa concluída e newsletter gerada!")
				else:
					st.success("✅ Pesquisa concluída.")
				
				# Adicionar resposta do assistente
				base_response = f"Pesquisa concluída! Encontrei dados sobre VCs latino-americanas nos setores: {sectors} e rounds: {rounds}."
				
				if output.get("newsletter_generated", False):
					base_response += f"\n\n📰 **Newsletter gerada com sucesso!** A newsletter foi salva e está disponível na seção 'Newsletters Geradas' acima."
				
				base_response += f"\n\n{output.get('message', '')}"
				
				st.session_state.messages.append({"role": "assistant", "content": base_response})
				st.rerun()
			except Exception as e:
				error_msg = f"Erro ao executar a pesquisa: {e}"
				st.session_state.messages.append({"role": "assistant", "content": error_msg})
				st.error(error_msg)
				st.rerun()

if run_research:
	with st.chat_message("assistant"):
		with st.spinner("Executando pesquisa com agentes..."):
			try:
				output = run_crew_with_params(sectors, rounds, user_input or "")
				
				# Mensagem baseada no resultado
				if output.get("newsletter_generated", False):
					st.success("✅ Pesquisa concluída e newsletter gerada!")
					st.info("📰 A newsletter foi salva e está disponível na seção 'Newsletters Geradas' acima.")
				else:
					st.success("✅ Pesquisa concluída.")
				
				st.rerun()  # Atualiza a página para mostrar novos CSVs e newsletters
				
			except Exception as e:
				st.error(f"Erro ao executar a pesquisa: {e}")
