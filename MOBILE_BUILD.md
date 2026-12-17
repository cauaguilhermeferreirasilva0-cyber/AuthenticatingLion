# Gerar o APK usando somente o celular

1. Abra github.com no navegador do Android.
2. Crie um repositório vazio chamado `AuthenticatingLion`.
3. Abra `Add file` e envie todo o conteúdo deste ZIP, mantendo as pastas.
4. Confirme o commit.
5. Abra a aba `Actions`.
6. Selecione `Build Authenticating Lion APK`.
7. Toque em `Run workflow`.
8. Aguarde a compilação terminar.
9. Abra a execução concluída e procure `Artifacts`.
10. Baixe `authenticating-lion-apk.zip`.
11. Extraia o ZIP no celular e instale o arquivo `.apk`.

O workflow está em `.github/workflows/build-apk.yml`. Ele compila a pasta `mobile` com Buildozer. O APK é uma versão Android inicial da interface. Para acessar o servidor, configure a URL HTTPS da API em `mobile/main.py` antes do build. Nunca coloque a chave privada de assinatura dentro do APK.

Para colocar um APK já compilado no GitHub, abra o repositório, toque em `Add file`, depois em `Upload files`, selecione o `.apk` e faça o commit. Para distribuir versões, prefira `Releases > Create a new release` e envie o APK em `Attach binaries`.
