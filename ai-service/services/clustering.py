from sklearn.cluster import KMeans

def cluster_colors(pixels, k=5):
    model = KMeans(n_clusters=k, n_init=10)
    model.fit(pixels)

    return model.cluster_centers_.astype(int).tolist()