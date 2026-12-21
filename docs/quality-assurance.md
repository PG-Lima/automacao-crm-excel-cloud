# Garantia de Qualidade e Estratégia de Testes

**English:** [Read the English version](quality-assurance.en.md).

## 1. Objetivo

Este documento descreve como o projeto automacao-crm-excel-cloud verifica o comportamento das aplicações, do armazenamento e do robô de automação.

A estratégia combina testes unitários, testes de integração HTTP e um teste de ponta a ponta com Chromium real. O objetivo é verificar comportamentos observáveis e caminhos de falha relevantes, não apenas executar linhas de código.

## 2. Níveis de teste

### 2.1 Testes unitários — tests/unit/

Verificam componentes isolados, incluindo:

- Validação e carregamento das configurações.
- Seleção de idioma, traduções e validação de caminhos de retorno.
- Conversão BRL/USD, arredondamento, cache e tratamento de respostas inválidas da fonte cambial.
- Consulta de negociações por data, incluindo filtros isolados, combinados e limites inclusivos.
- Geração dos relatórios Excel em português e inglês.
- Sanitização de nomes, validação de arquivos XLSX, persistência, hashes, versões e rollback do armazenamento.
- Configuração de logs e tratamento dos recursos do navegador.
- Funções de login, download, upload e orquestração do robô.

### 2.2 Testes de integração — tests/integration/

Utilizam o TestClient do FastAPI para enviar requisições HTTP reais às aplicações locais de demonstração.

Os cenários cobrem:

- Login válido e inválido, logout e proteção de rotas.
- Preferências de idioma independentes.
- Painel do CRM em BRL e USD, incluindo indisponibilidade da cotação.
- Exportação de relatórios Excel nos dois idiomas.
- Validação de datas e respostas de erro.
- Upload de arquivos válidos, arquivos com extensão inválida e planilhas corrompidas.
- Persistência de arquivos, hash SHA-256 e histórico de versões no SQLite.

### 2.3 Teste de ponta a ponta — tests/e2e/

O teste E2E inicia os dois servidores FastAPI em portas locais disponíveis e utiliza Chromium real controlado por Playwright.

O robô executa a sequência completa:

1. Acessa e autentica no CRM.
2. Solicita a exportação do relatório.
3. Baixa a planilha Excel.
4. Acessa e autentica na Cloud Library.
5. Envia o arquivo pela interface web.
6. Verifica a confirmação, o arquivo armazenado, o hash SHA-256 e a versão registrada no SQLite.
7. Verifica o arquivo de log e confirma que as senhas demonstrativas não foram registradas.

Esse teste utiliza aplicações fictícias, credenciais de teste e armazenamento temporário. Não acessa sistemas corporativos.

## 3. Integração contínua

O workflow .github/workflows/ci.yml executa automaticamente em pushes para main e em pull requests.

A pipeline:

1. Prepara Python 3.14.
2. Instala o projeto e as dependências de desenvolvimento.
3. Instala Chromium pelo Playwright.
4. Executa testes unitários, de integração e E2E.
5. Gera o relatório de cobertura do pacote crm_cloud_demo.
6. Exige pelo menos 100% de cobertura de linhas nesse pacote.
7. Executa o Ruff para verificar a qualidade e a organização estática do código.

A configuração atual da CI exige cobertura de linhas. A medição de branches descrita neste documento foi executada localmente com a opção --cov-branch; ela não é, no momento, um requisito separado do workflow.

Execuções antigas da mesma branch podem ser canceladas para priorizar a validação do commit mais recente.

## 4. Como reproduzir os testes localmente

No PowerShell, com o ambiente virtual ativado:

```powershell
$env:PLAYWRIGHT_BROWSERS_PATH = "$PWD\.playwright-browsers"
python -m playwright install chromium

python -m pytest tests -v --cov=crm_cloud_demo --cov-branch --cov-report=term-missing --cov-fail-under=100
python -m ruff check src tests
```

A opção --cov-branch inclui as ramificações condicionais no relatório de cobertura. O teste E2E necessita que o Chromium esteja instalado no diretório configurado por PLAYWRIGHT_BROWSERS_PATH.

## 5. Como interpretar a cobertura

A cobertura de linhas mede as instruções executáveis do pacote Python crm_cloud_demo consideradas pelo Coverage.py. Com --cov-branch, o relatório também mede os caminhos de decisão das condições.

Mesmo uma medição de 100% de linhas e branches não significa que:

- Todo comportamento possível foi testado.
- Todas as combinações de entradas foram formalmente verificadas.
- As dependências de terceiros ou os templates HTML possuem 100% de cobertura.
- A aplicação recebeu auditoria de segurança ou teste de invasão.
- O projeto está pronto para operar sistemas empresariais reais.

A cobertura é uma evidência útil, mas deve ser analisada junto com os cenários, as verificações E2E, as limitações conhecidas e a revisão do código.

## 6. Limitações e escopo

- Os testes cambiais usam respostas controladas para garantir resultados determinísticos; a disponibilidade da API externa depende de conexão e do provedor.
- O E2E comprova o fluxo nas aplicações fictícias locais, não em CRMs, bibliotecas ou sistemas corporativos reais.
- A proteção CSRF e a limitação de tentativas de login permanecem pendentes antes de qualquer exposição pública.
- A suíte não constitui uma certificação de segurança nem substitui revisão independente.

O resultado deve ser apresentado como validação automatizada de uma demonstração independente e educacional.


## 7. Evidência da execução de CI

**Execução verificada em 23 de novembro de 2026:** [GitHub Actions — execução 45234968343](https://github.com/PG-Lima/automacao-crm-excel-cloud/actions/runs/45234968343).

| Verificação | Resultado |
|---|---:|
| Testes unitários, integração e E2E | 111 aprovados |
| Instruções executáveis do pacote | 634 |
| Instruções não cobertas | 0 |
| Cobertura de linhas do pacote | 100% |
| Verificação Ruff | Aprovada |
| Fluxo real com Chromium e Playwright | Aprovado |

O ambiente de CI utilizou Python 3.14. A execução confirmou o fluxo de autenticação, download, upload, persistência, hash, versionamento e registro em log, além dos cenários unitários e de integração.

Esse resultado é uma fotografia da execução indicada. Novos commits continuam sendo revalidados automaticamente pela pipeline.

## 8. Evidência de execução local

**Execução local verificada em 21 de dezembro de 2026**, em Windows com Python 3.14.8. A suíte completa foi executada com cobertura de linhas e branches habilitada.

| Verificação | Resultado |
|---|---:|
| Testes unitários, integração e E2E | 115 aprovados |
| Instruções executáveis do pacote | 634 |
| Instruções não cobertas | 0 |
| Branches analisadas | 116 |
| Branches parciais | 0 |
| Cobertura de linhas | 100% |
| Cobertura de branches | 100% |
| Verificação Ruff | Aprovada |
| Código de saída do pytest | 0 |

Quatro testes unitários adicionais exercitam a consulta de negociações sem filtros de data, somente com data inicial, somente com data final e com ambas as datas. Os cenários verificam a inclusão dos registros nos limites informados.

Esta é uma evidência de execução local, não uma execução do GitHub Actions. A CI mantém a exigência configurada de cobertura de linhas; a cobertura completa de branches foi confirmada pela execução local com --cov-branch.
