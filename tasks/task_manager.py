import random
from collections import defaultdict, deque

"""
Açıklama: Verilen data listesinden basit rastgele örnekleme ile sample_size kadar örnek seçer.

Input:
data: Elemanları herhangi bir tipte (örnek: karakter isimleri, sayılar vb.) liste
sample_size: örneklem büyüklüğü (int)

Örnek Input:
    data = list(range(100))
    sample_size = 10
Output: Seçilen örneklem listesi.
"""
def simple_random_sampling(data: list, sample_size: int) -> list:
    if not data or sample_size <= 0:
        return []
    return random.sample(data, min(sample_size, len(data)))


"""
Açıklama: data listesinden, ilk elemanı rastgele seçip, ardından her step adımda bir eleman seçerek sistematik örnekleme yapar.
Input:
data: liste
step: adım sayısı (int)
Örnek Input:
    data = list(range(100))
    step = 3
Output: Seçilen örneklem listesi.
"""
def systematic_sampling(data: list, step: int) -> list:
    if not data or step <= 0:
        return []
    start = random.randint(0, min(step, len(data)) - 1)
    return data[start::step]


"""
Açıklama: data listesini strata_key fonksiyonuna göre katmanlara ayırır ve her katmandan sample_size_per_stratum kadar örnek rastgele seçer.
Input:
    data: liste
    strata_key: her elemana uygulanacak, katman bilgisini döndüren fonksiyon (ör: karakterin mesleği)
    sample_size_per_stratum: her katmandan örnek büyüklüğü (int)
Örnek Input:
    data = [{'name': 'Walt', 'role': 'chemist'},
                {'name': 'Jesse', 'role': 'assistant'},
                {'name': 'Gus', 'role': 'boss'},
                {'name': 'Mike', 'role': 'boss'}]
    strata_key = filter gibi bir fonksiyon olabilir.
    sample_size_per_stratum = 2
Output: Örneklem listesi.
"""
def stratified_sampling(data: list, strata_key: callable, sample_size_per_stratum: int) -> list:
    if not data or sample_size_per_stratum <= 0:
        return []

    strata = defaultdict(list)
    for item in data:
        strata[strata_key(item)].append(item)

    sample = []
    for items in strata.values():
        k = min(sample_size_per_stratum, len(items))
        sample.extend(random.sample(items, k))
    return sample


"""
Açıklama: clusters sözlüğünden belirtilen cluster_ids kümelerindeki tüm elemanları seçerek örneklem oluşturur.
Input:
    clusters: anahtar küme id’si (str veya int), değer kümedeki elemanların listesi
    cluster_ids: seçilecek kümelerin listesi
Örnek Input:
     clusters = {
        'cluster1': [1,2,3],
        'cluster2': [4,5],
        'cluster3': [6,7,8]
    }
    cluster_ids = ['cluster1', 'cluster3']
Output: Seçilen tüm elemanları içeren liste.
"""
def cluster_sampling(clusters: dict, cluster_ids: list) -> list:
    sample = []
    for cluster_id in cluster_ids:
        if cluster_id in clusters:
            sample.extend(clusters[cluster_id])
    return sample


"""
Açıklama: data listesinden, kolay erişilebilir ilk max_samples elemanı seçer.
Input:
    data: liste
    max_samples: maksimum örneklem sayısı
Örnek Input:
    data = list(range(50))
    max_samples = 10
Output: Örneklem listesi.
"""
def convenience_sampling(data: list, max_samples: int) -> list:
    if not data or max_samples <= 0:
        return []
    return data[:max_samples]


"""
Açıklama: judge_func fonksiyonuna göre data listesindeki elemanları seçer. Bu fonksiyon True dönen elemanlar seçilir.
Input:
    data: liste
    judge_func: elemana uygulanan ve bool döndüren fonksiyon

Output: Seçilen elemanların listesi.
"""
def judgmental_sampling(data: list, judge_func: callable) -> list:
    return [item for item in data if judge_func(item)]


"""
Açıklama: data listesini strata_key ile katmanlara ayırır, ve her katmandan quotas sözlüğünde belirtilen adet kadar örnek seçer (ilk gelenlerden).

Input:
    data: liste
    strata_key: katman belirleyici fonksiyon
    quotas: anahtar katman ismi, değer o katmandan seçilecek örnek sayısı (int)
Örnek Input:
    data = [{'name': 'Walt', 'role': 'chemist'},
            {'name': 'Jesse', 'role': 'assistant'},
            {'name': 'Gus', 'role': 'boss'},
            {'name': 'Mike', 'role': 'boss'}]
    quotas = {'chemist': 1, 'assistant': 1, 'boss': 1}
Output: Örneklem listesi.
"""
def quota_sampling(data: list, strata_key: callable, quotas: dict) -> list:
    counts = defaultdict(int)
    sample = []
    for item in data:
        stratum = strata_key(item)
        limit = quotas.get(stratum, 0)
        if limit > 0 and counts[stratum] < limit:
            sample.append(item)
            counts[stratum] += 1
    return sample


"""
Açıklama: seed_ids listesinden başlanarak, her elemanın get_neighbors fonksiyonu ile bulunan bağlılarını da örnekleme dahil ederek snowball sampling yapar. Toplam max_samples eleman seçer.

Input:
    data: liste (örneklem havuzu)
    seed_ids: başlanacak örneklerin id listesi
    get_neighbors: bir elemanın bağlantılı olduğu elemanları döndüren fonksiyon
    max_samples: maksimum örneklem sayısı

Output: Seçilen örneklem listesi.

"""
def snowball_sampling(data: list, seed_ids: list, get_neighbors: callable, max_samples: int) -> list:
    if not data or not seed_ids or max_samples <= 0:
        return []

    if all(isinstance(item, dict) and "id" in item for item in data):
        pool = {item["id"]: item for item in data}
    else:
        pool = {item: item for item in data}

    visited = set()
    queue = deque(seed_ids)
    sample = []

    while queue and len(sample) < max_samples:
        current = queue.popleft()
        if current in visited or current not in pool:
            continue
        visited.add(current)
        sample.append(pool[current])

        for neighbor in get_neighbors(current) or []:
            if neighbor not in visited and neighbor in pool:
                queue.append(neighbor)

    return sample
