class AdCampaign:
    def __init__(self):
        self.audience = ""
        self.budget = 0
        self.channels = []
        self.start_date = None
        self.end_date = None
        self.targeting = ""
        self.metrics = []

    def show_info(self):
        print("=== Рекламная кампания ===")
        print(f"Аудитория: {self.audience}")
        print(f"Бюджет: {self.budget}")
        print(f"Каналы: {', '.join(self.channels)}")
        print(f"Период: {self.start_date} - {self.end_date}")
        print(f"Таргетинг: {self.targeting}")
        print(f"Метрики: {', '.join(self.metrics)}")
        print("=========================")


class CampaignBuilder:
    def __init__(self):
        self._campaign = AdCampaign()

    def set_audience(self, audience):
        self._campaign.audience = audience
        return self

    def set_budget(self, budget):
        self._campaign.budget = budget
        return self

    def add_channel(self, channel):
        self._campaign.channels.append(channel)
        return self

    def set_schedule(self, start_date, end_date):
        self._campaign.start_date = start_date
        self._campaign.end_date = end_date
        return self

    def set_targeting(self, targeting):
        self._campaign.targeting = targeting
        return self

    def add_metric(self, metric):
        self._campaign.metrics.append(metric)
        return self

    def build(self):
        return self._campaign


class CampaignDirector:
    def create_social_media_campaign(self, builder):
        return (builder
            .set_audience("Молодежь 18-35 лет, Казахстан")
            .set_budget(500000)
            .add_channel("Instagram")
            .add_channel("TikTok")
            .set_schedule("2026-05-15", "2026-06-15")
            .set_targeting("Интересы: спорт, музыка, технологии")
            .add_metric("Клики")
            .add_metric("Конверсии")
            .build())


if __name__ == "__main__":
    builder = CampaignBuilder()
    director = CampaignDirector()

    social_campaign = director.create_social_media_campaign(builder)
    social_campaign.show_info()

    custom_campaign = (CampaignBuilder()
        .set_audience("Бизнесмены Алматы")
        .set_budget(1200000)
        .add_channel("Google")
        .add_channel("Facebook")
        .set_schedule("2026-05-20", "2026-07-01")
        .set_targeting("Ключевые слова: недвижимость")
        .add_metric("Показы")
        .build())

    custom_campaign.show_info()