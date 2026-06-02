from django.db.models import Max

from .models import GaleriaImagem, GaleriaItem


class GaleriaItemService:

    @staticmethod
    def create(validated_data: dict) -> GaleriaItem:
        validated_data["ativo"] = True
        return GaleriaItem.objects.create(**validated_data)

    @staticmethod
    def definir_capa(item: GaleriaItem, arquivo) -> GaleriaItem:
        item.capa = arquivo
        item.save()
        return item

    @staticmethod
    def soft_delete(item: GaleriaItem) -> None:
        item.ativo = False
        item.save()


class GaleriaImagemService:

    @staticmethod
    def adicionar_imagens(item: GaleriaItem, arquivos: list) -> list:
        ordem_atual = (
            item.imagens.aggregate(maximo=Max("ordem_exibicao"))["maximo"] or 0
        )
        criadas = []
        for arquivo in arquivos:
            ordem_atual += 1
            criadas.append(
                GaleriaImagem.objects.create(
                    galeria_item=item,
                    imagem=arquivo,
                    ordem_exibicao=ordem_atual,
                )
            )
        return criadas

    @staticmethod
    def reordenar(item: GaleriaItem, ordens: list) -> None:
        ids_validos = set(item.imagens.values_list("id", flat=True))
        for entrada in ordens:
            imagem_id = entrada["id"]
            if imagem_id not in ids_validos:
                continue
            GaleriaImagem.objects.filter(pk=imagem_id).update(
                ordem_exibicao=entrada["ordem_exibicao"]
            )

    @staticmethod
    def soft_delete(imagem: GaleriaImagem) -> None:
        imagem.ativo = False
        imagem.save()
