import '../models/filme.dart';
import '../repositories/filme_repository.dart';
import '../repositories/usuario_repository.dart';
import 'sessao_service.dart';

class ErroDeFilmes implements Exception {
  ErroDeFilmes(this.mensagem);

  final String mensagem;

  @override
  String toString() => mensagem;
}

class FilmeService {
  FilmeService(this.repositorio, this.sessao);

  final FilmeRepository repositorio;
  final SessaoService sessao;

  String get _token {
    final token = sessao.token;
    if (token == null || token.isEmpty) {
      throw ErroDeFilmes('Você precisa entrar para consultar seus filmes.');
    }
    return token;
  }

  Future<List<Filme>> listar({
    String? titulo,
    bool? assistido,
  }) async {
    try {
      return await repositorio.listar(
        _token,
        titulo: titulo,
        assistido: assistido,
      );
    } on RecusaDaApi catch (e) {
      throw ErroDeFilmes(e.mensagem);
    } catch (e) {
      if (e is ErroDeFilmes) rethrow;
      throw ErroDeFilmes(
        'Não consegui falar com a API. O uvicorn está rodando?',
      );
    }
  }

  Future<Filme> buscar(int id) async {
    try {
      return await repositorio.buscar(_token, id);
    } on RecusaDaApi catch (e) {
      throw ErroDeFilmes(e.mensagem);
    } catch (e) {
      if (e is ErroDeFilmes) rethrow;
      throw ErroDeFilmes(
        'Não consegui falar com a API. O uvicorn está rodando?',
      );
    }
  }

  Future<Filme> criar({
    required String titulo,
    required String diretor,
    required int ano,
    required String genero,
    required int duracaoMinutos,
    required bool assistido,
  }) async {
    try {
      return await repositorio.criar(
        _token,
        titulo: titulo,
        diretor: diretor,
        ano: ano,
        genero: genero,
        duracaoMinutos: duracaoMinutos,
        assistido: assistido,
      );
    } on RecusaDaApi catch (e) {
      throw ErroDeFilmes(e.mensagem);
    } catch (e) {
      if (e is ErroDeFilmes) rethrow;
      throw ErroDeFilmes(
        'Não consegui falar com a API. O uvicorn está rodando?',
      );
    }
  }

  Future<Filme> atualizar(
    int id, {
    required String titulo,
    required String diretor,
    required int ano,
    required String genero,
    required int duracaoMinutos,
    required bool assistido,
  }) async {
    try {
      return await repositorio.atualizar(
        _token,
        id,
        titulo: titulo,
        diretor: diretor,
        ano: ano,
        genero: genero,
        duracaoMinutos: duracaoMinutos,
        assistido: assistido,
      );
    } on RecusaDaApi catch (e) {
      throw ErroDeFilmes(e.mensagem);
    } catch (e) {
      if (e is ErroDeFilmes) rethrow;
      throw ErroDeFilmes(
        'Não consegui falar com a API. O uvicorn está rodando?',
      );
    }
  }

  Future<void> excluir(int id) async {
    try {
      await repositorio.excluir(_token, id);
    } on RecusaDaApi catch (e) {
      throw ErroDeFilmes(e.mensagem);
    } catch (e) {
      if (e is ErroDeFilmes) rethrow;
      throw ErroDeFilmes(
        'Não consegui falar com a API. O uvicorn está rodando?',
      );
    }
  }
}
